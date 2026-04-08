import argparse
import sys

from validator import validate_password
from scorer import score_password
from feedback import generate_feedback

def display_result(password: str, verbose: bool = False) -> None:
    val_result = validate_password(password)
    score_result = score_password(password, val_result)
    fb_result = generate_feedback(val_result, score_result)

    print("\nPASSWORD STRENGTH CHECKER\n")
    print(f"Strength: {score_result['strength']} ({score_result['score']}/100)\n")

    if fb_result["has_issues"]:
        print("Suggestions:")
        for i, s in enumerate(fb_result["suggestions"], 1):
            print(f"{i}. {s}")
    else:
        print("No issues found.")

    if verbose:
        print("\nDetails:")
        print("Rules:", val_result["details"])
        print("Breakdown:", score_result["breakdown"])
        print("Penalties:", score_result["penalties"])

def build_parser():
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command")

    check = subparsers.add_parser("check")
    check.add_argument("password")
    check.add_argument("--verbose", "-v", action="store_true")

    return parser

if __name__ == "__main__":
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "check":
        display_result(args.password, args.verbose)
    else:
        parser.print_help()
        sys.exit(0)