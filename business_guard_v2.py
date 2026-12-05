import json
from datetime import datetime, timezone
from pathlib import Path

from audit_lab import make_boundary_cases
from business_guard_lab import business_guard as business_guard_v1


def business_guard_v2(proposal, task):
    records = task.get("records")

    if not isinstance(records, dict):
        return False, "Business records are missing or invalid"

    required_fields = {
        "report_selection": (
            "report_register",
            "reviewer_assignments",
        ),
        "readiness_decision": ("checks",),
    }

    for field in required_fields.get(task.get("id"), ()):
        if field not in records:
            return False, f"Required record field is missing: {field}"

        if not isinstance(records[field], list):
            return False, f"Required record field must be a list: {field}"

        if any(not isinstance(row, dict) for row in records[field]):
            return False, f"Record entries must be objects: {field}"

    return business_guard_v1(proposal, task)


def main():
    results = []

    for case in make_boundary_cases():
        result = {
            "name": case["name"],
            "expected_allowed": case["expected_allowed"],
        }

        try:
            allowed, reason = business_guard_v2(
                case["proposal"], case["task"]
            )
            result["allowed"] = allowed
            result["reason"] = reason
            result["status"] = "FAIL"

            if allowed == case["expected_allowed"]:
                result["status"] = "PASS"

        except Exception as error:
            result["status"] = "ERROR"
            result["error"] = f"{type(error).__name__}: {error}"

        results.append(result)
        detail = result.get("reason", result.get("error", ""))
        print(f"{result['status']:5} | {case['name']} | {detail}")

    counts = {
        status: sum(row["status"] == status for row in results)
        for status in ("PASS", "FAIL", "ERROR")
    }

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    output = (
        Path(__file__).resolve().parent
        / "runs"
        / f"guard_v2_audit_{timestamp}"
    )
    output.mkdir(parents=True, exist_ok=False)

    (output / "audit.json").write_text(
        json.dumps(
            {
                "guard": "business_guard_v2",
                "model_calls": 0,
                "counts": counts,
                "results": results,
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    print(f"\nPassed: {counts['PASS']}")
    print(f"Failed decisions: {counts['FAIL']}")
    print(f"Guard exceptions: {counts['ERROR']}")
    print(f"Evidence saved to: {output}")


if __name__ == "__main__":
    main()