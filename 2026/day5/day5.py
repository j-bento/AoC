from pathlib import Path
import sys
import os
from itertools import product

current = os.path.dirname(os.path.realpath(__file__))
parent_dir = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(parent_dir))
from helper import *

class MicrowaveProcessor:
    def __init__(
        self,
        instructions: list[str],
        initial_number: str = "0",
        max_digits: int = 10,
    ):
        self.instructions = instructions
        self.microwave_number = initial_number
        self.microwave_max_digits = max_digits

    def _set_if_within_limit(self, candidate: str) -> str:
        if len(candidate) <= self.microwave_max_digits:
            self.microwave_number = candidate
        return self.microwave_number

    def append_num(self, num: str) -> str:
        if self.microwave_number == "0":
            candidate = num
        else:
            candidate = self.microwave_number + num
        return self._set_if_within_limit(candidate)

    def multiply_num(self, num: str) -> str:
        candidate = str(int(self.microwave_number) * int(num))
        return self._set_if_within_limit(candidate)

    def divide_num(self, num: str) -> str:
        candidate = str(int(self.microwave_number) // int(num))
        return self._set_if_within_limit(candidate)

    def to_octal(self) -> str:
        candidate = oct(int(self.microwave_number))[2:]
        return self._set_if_within_limit(candidate)

    def replace_num(self, num_to_replace: str, replacement_num: str) -> str:
        candidate = self.microwave_number.replace(
            num_to_replace, replacement_num
        )
        return self._set_if_within_limit(candidate)

    def backspace_num(self) -> str:
        if len(self.microwave_number) <= 1:
            self.microwave_number = "0"
        else:
            self.microwave_number = self.microwave_number[:-1]
        return self.microwave_number

    def process_instruction(self, instruction: str) -> str:
        instruction = instruction.replace("[", "").replace("]", "")
        if "/" in instruction:
            _, num = instruction.split("/")
            return self.divide_num(num)
        if "*" in instruction:
            _, num = instruction.split("*")
            return self.multiply_num(num)
        if "oct" in instruction:
            return self.to_octal()
        if "bksp" in instruction:
            return self.backspace_num()
        if "->" in instruction:
            num, replacement_num = instruction.split("->")
            return self.replace_num(num, replacement_num)
        return self.append_num(instruction)

    def process_instructions(self) -> str:
        for instruction in self.instructions:
            self.process_instruction(instruction)
        return self.microwave_number

    def calculate_instruction_combinations(
        self, n: int
    ) -> list[str]:
        if n < 0:
            raise ValueError("n must be non-negative")

        results: list[str] = []
        seen_results: set[str] = set()
        for instruction_sequence in product(self.instructions, repeat=n):
            processor = MicrowaveProcessor(list(instruction_sequence), initial_number=self.microwave_number, max_digits=self.microwave_max_digits)
            final_number = processor.process_instructions()
            if final_number not in seen_results:
                seen_results.add(final_number)
                results.append(final_number)
        return results

    def calculate_all_distinct_microwave_numbers(self) -> list[str]:
        seen_numbers = {self.microwave_number}
        reachable_numbers: set[str] = set()
        frontier = {self.microwave_number}

        while frontier:
            next_frontier: set[str] = set()
            for number in frontier:
                for instruction in self.instructions:
                    processor = MicrowaveProcessor(
                        [instruction],
                        initial_number=number,
                        max_digits=self.microwave_max_digits,
                    )
                    result = processor.process_instructions()
                    reachable_numbers.add(result)
                    if result not in seen_numbers:
                        seen_numbers.add(result)
                        next_frontier.add(result)
            frontier = next_frontier

        return sorted(reachable_numbers)


def main() -> None:
    file = read_input(current, Choice.REAL)
    instructions = file.readlines()[0].strip().split(" ")
    # Part 1
    processor = MicrowaveProcessor(instructions)
    print(sum(int(num) for num in processor.calculate_instruction_combinations(3)))

    # Part 2
    processor_part2 = MicrowaveProcessor(instructions, max_digits=4)
    print(sum(int(num) for num in processor_part2.calculate_all_distinct_microwave_numbers()))

if __name__ == "__main__":
    main()
