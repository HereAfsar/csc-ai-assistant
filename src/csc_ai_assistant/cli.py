"""Command line interface for CSC AI Assistant."""

from __future__ import annotations

import argparse
import sys

from . import __version__
from .ai import AIUnavailable, ai_configured, improve_draft
from .letters import grievance_draft, rti_draft
from .services import checklist_text, list_services
from .specs import PRESETS, check_dimensions, check_image_file


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="csc-ai",
        description="Offline-first AI toolkit for CSC and digital service counters in India.",
    )
    parser.add_argument("--version", action="version", version=f"csc-ai {__version__}")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("services", help="List supported services")

    checklist = subparsers.add_parser("checklist", help="Print a document checklist")
    checklist.add_argument("service", help="Service key, for example pan_new")
    checklist.add_argument("--language", choices=("en", "hi"), default="en")

    subparsers.add_parser("presets", help="List photo and signature presets")

    spec = subparsers.add_parser("spec", help="Check an image against a preset")
    spec.add_argument("preset", help="Preset key, for example nsdl_photo")
    spec.add_argument("image", nargs="?", help="Path to a JPG or PNG file")
    spec.add_argument("--width", type=int, help="Width in pixels, instead of a file")
    spec.add_argument("--height", type=int, help="Height in pixels, instead of a file")
    spec.add_argument("--size-kb", type=float, help="File size in KB, instead of a file")

    rti = subparsers.add_parser("rti", help="Draft an RTI application")
    rti.add_argument("--name", required=True)
    rti.add_argument("--address", required=True)
    rti.add_argument("--authority", required=True)
    rti.add_argument("--subject", required=True)
    rti.add_argument("--question", action="append", required=True)

    grievance = subparsers.add_parser("grievance", help="Draft a grievance letter")
    grievance.add_argument("--name", required=True)
    grievance.add_argument("--address", required=True)
    grievance.add_argument("--department", required=True)
    grievance.add_argument("--subject", required=True)
    grievance.add_argument("--problem", required=True)
    grievance.add_argument("--action", required=True)
    grievance.add_argument("--reference", default="")

    subparsers.add_parser("ai-check", help="Check whether optional AI drafting is configured")

    improve = subparsers.add_parser("improve", help="Improve a draft with the configured AI model")
    improve.add_argument("text")
    improve.add_argument("--instruction", default="Make this draft clear and polite.")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "services":
            for service in list_services():
                print(f"{service.key:20} {service.name_en} / {service.name_hi}")
        elif args.command == "checklist":
            print(checklist_text(args.service, args.language))
        elif args.command == "presets":
            for preset in PRESETS.values():
                size = (
                    f"{preset.width_px}x{preset.height_px} px, "
                    if preset.width_px and preset.height_px
                    else ""
                )
                print(f"{preset.key:24} {preset.label}: {size}max {preset.max_size_kb:g} KB")
        elif args.command == "spec":
            if args.image:
                result = check_image_file(args.preset, args.image)
            elif args.width and args.height and args.size_kb is not None:
                result = check_dimensions(args.preset, args.width, args.height, args.size_kb)
            else:
                print("Give an image path, or --width, --height and --size-kb.", file=sys.stderr)
                return 2
            print(result.summary())
            return 0 if result.ok else 1
        elif args.command == "rti":
            print(
                rti_draft(args.name, args.address, args.authority, args.subject, args.question)
            )
        elif args.command == "grievance":
            print(
                grievance_draft(
                    args.name,
                    args.address,
                    args.department,
                    args.subject,
                    args.problem,
                    args.action,
                    args.reference,
                )
            )
        elif args.command == "ai-check":
            if ai_configured():
                print("AI drafting is configured through environment variables.")
            else:
                print("AI drafting is off. Set OPENAI_API_KEY and OPENAI_MODEL to enable it.")
                print("All offline tools work without AI.")
        elif args.command == "improve":
            print(improve_draft(args.text, args.instruction))
    except (KeyError, ValueError, AIUnavailable) as error:
        print(str(error), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
