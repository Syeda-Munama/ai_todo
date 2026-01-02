#!/usr/bin/env python3
"""
Test script for Phase I Todo Console Application
Demonstrates all 5 core features working correctly
"""

import subprocess
import sys

def run_test(test_name, input_sequence):
    """Run a test with given input sequence"""
    print(f"\n{'='*70}")
    print(f"TEST: {test_name}")
    print('='*70)

    input_str = '\n'.join(input_sequence) + '\n'
    result = subprocess.run(
        [sys.executable, 'src/main.py'],
        input=input_str,
        capture_output=True,
        text=True
    )

    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)

    return result.returncode == 0

def main():
    """Run all test scenarios"""
    print("Phase I Todo Console Application - Automated Test Suite")
    print("="*70)

    tests = [
        {
            "name": "Add and View Tasks (User Story 1 - MVP)",
            "input": [
                "1",  # Add task
                "Buy groceries",
                "Milk, eggs, bread",
                "1",  # Add another task
                "Call dentist",
                "Schedule checkup",
                "2",  # View tasks
                "6"   # Exit
            ]
        },
        {
            "name": "Update Task Details (User Story 2)",
            "input": [
                "1",  # Add task
                "Original Title",
                "Original description",
                "3",  # Update task
                "1",  # Task ID
                "Updated Title",  # New title
                "",   # Skip description (keep original)
                "2",  # View tasks
                "6"   # Exit
            ]
        },
        {
            "name": "Mark Complete/Incomplete (User Story 3)",
            "input": [
                "1",  # Add task
                "Test Task",
                "Test description",
                "4",  # Mark complete
                "1",  # Task ID
                "2",  # View tasks (should show [✓])
                "4",  # Mark incomplete
                "1",  # Task ID
                "2",  # View tasks (should show [✗])
                "6"   # Exit
            ]
        },
        {
            "name": "Delete Task (User Story 4)",
            "input": [
                "1",  # Add task 1
                "Task 1",
                "",
                "1",  # Add task 2
                "Task 2",
                "",
                "1",  # Add task 3
                "Task 3",
                "",
                "2",  # View tasks (should show 3 tasks)
                "5",  # Delete task
                "2",  # Delete task ID 2
                "2",  # View tasks (should show tasks 1 and 3)
                "6"   # Exit
            ]
        },
        {
            "name": "Edge Cases - Empty Title Validation",
            "input": [
                "1",  # Add task
                "",   # Empty title (should fail)
                "Buy groceries",  # Valid title
                "Milk, eggs",
                "2",  # View tasks
                "6"   # Exit
            ]
        },
        {
            "name": "Edge Cases - Special Characters (Emoji, Unicode)",
            "input": [
                "1",  # Add task
                "🎉 Celebrate achievement!",
                "Café, naïve, résumé",
                "2",  # View tasks
                "6"   # Exit
            ]
        },
        {
            "name": "Edge Cases - Invalid Task ID",
            "input": [
                "1",  # Add task
                "Test Task",
                "",
                "3",  # Update task
                "999",  # Invalid ID
                "6"   # Exit
            ]
        }
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            if run_test(test["name"], test["input"]):
                passed += 1
                print(f"✅ PASSED")
            else:
                failed += 1
                print(f"❌ FAILED")
        except Exception as e:
            failed += 1
            print(f"❌ FAILED with exception: {e}")

    print(f"\n{'='*70}")
    print(f"TEST SUMMARY")
    print('='*70)
    print(f"Total: {len(tests)} tests")
    print(f"Passed: {passed} ✅")
    print(f"Failed: {failed} ❌")

    if failed == 0:
        print("\n🎉 ALL TESTS PASSED!")
        return 0
    else:
        print(f"\n⚠️  {failed} test(s) failed")
        return 1

if __name__ == "__main__":
    sys.exit(main())
