"""
Teacher quiz: asks the user to add two numbers, waits up to 60 seconds
for an answer, and reports Correct or Incorrect. If no answer arrives
in time, the application stops.
"""

import os
import queue
import sys
import threading


class Teacher:
    def __init__(self, operand1: int, operand2: int, timeout_seconds: int = 60):
        self.operand1 = operand1
        self.operand2 = operand2
        self.timeout_seconds = timeout_seconds

    def expected_answer(self) -> int:
        return self.operand1 + self.operand2

    def ask_question(self) -> str:
        return f"What is {self.operand1} + {self.operand2}? "

    def _read_input(self, answers: queue.Queue) -> None:
        """Runs in a background thread so the main thread can enforce the timeout."""
        try:
            answers.put(input())
        except EOFError:
            answers.put(None)

    def wait_for_answer(self):
        """Return the user's answer as a string, or None if the time runs out."""
        answers = queue.Queue()
        reader = threading.Thread(target=self._read_input, args=(answers,), daemon=True)
        reader.start()
        try:
            return answers.get(timeout=self.timeout_seconds)
        except queue.Empty:
            return None

    def validate(self, answer: str) -> bool:
        try:
            return int(answer.strip()) == self.expected_answer()
        except ValueError:
            return False

    def run(self) -> None:
        print(self.ask_question(), end="", flush=True)
        print(f"(you have {self.timeout_seconds} seconds)")

        answer = self.wait_for_answer()
        if answer is None:
            print(f"\nNo answer within {self.timeout_seconds} seconds. Stopping the application.")
            sys.stdout.flush()
            # The input thread is still blocked on stdin; exit the process directly.
            os._exit(1)

        if self.validate(answer):
            print("Correct")
        else:
            print(f"Incorrect (the answer is {self.expected_answer()})")


if __name__ == "__main__":
    Teacher(3, 6, timeout_seconds=60).run()