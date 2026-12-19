from abc import abstractmethod
from dataclasses import dataclass
from typing import Iterable, Optional
from pathlib import Path
from adventofcoderunner.inputfile import ExampleFile, InputFile

class DayCode():
  input: InputFile
  result: RunResult

  def __init__(self, input: InputFile):
    self.input = input

    try:
      self.result = self.run()
    except Exception as e:
      self.result = RunResult(exception=e)

    input.stream.close()

  @abstractmethod
  def run(self) -> RunResult:
    ...

@dataclass(frozen=True)
class RunResult:
  part_1_answer: int | str | None = None
  part_2_answer: int | str | None = None
  exception: Exception | None = None

def get_examples_for_day(day_index: int) -> Iterable[ExampleFile]:
  return [ExampleFile(f) for f in Path(f'data/day{day_index}').iterdir() if f.name.startswith('example')]

def get_input_for_day(day_index: int) -> InputFile:
  return InputFile(Path(f'data/day{day_index}/input.txt'))

def run_code_for_day[T : DayCode](day_code: type[T], day_index: int) -> None:
  from optparse import OptionParser
  parser = OptionParser()
  parser.add_option('-e', '--example', help='Example file', action='store_true', default=False, dest='example')
  (options, args) = parser.parse_args()

  if len(args) == 0:
    run_code_for_day_default_files(day_code, day_index)
  else:
    if options.example:
      run_code_for_day_custom_example(day_code, day_index, args[0])
    else:
      run_code_for_day_custom_input(day_code, day_index, args[0])

def run_code_for_day_custom_example[T : DayCode](day_code: type[T], day_index: int, filename: str) -> T:
  input_file = ExampleFile(Path(f'data/day{day_index}') / filename)

  passing = True
  print(f'For example file {input_file.filepath.stem}:')
  example_output = day_code(input_file)
  dayresult = example_output.result

  if dayresult.exception:
    print(f'Exception occurred: {dayresult.exception}')
    return example_output

  if dayresult.part_1_answer is not None:
    if input_file.expected_answer_p1 is not None:
      matches = dayresult.part_1_answer == input_file.expected_answer_p1
      passing &= matches
      print(f'Part 1 answer: {dayresult.part_1_answer} / Expected: {input_file.expected_answer_p1} / Pass: {matches}')
    else:
      print(f'Part 1 answer: {dayresult.part_1_answer} / (No expected answer)')

  if dayresult.part_2_answer is not None:
    if input_file.expected_answer_p2 is not None:
      matches = dayresult.part_2_answer == input_file.expected_answer_p2
      passing &= matches
      print(f'Part 2 answer: {dayresult.part_2_answer} / Expected: {input_file.expected_answer_p2} / Pass: {matches}')
    else:
      print(f'Part 2 answer: {dayresult.part_2_answer} / (No expected answer)')

  print()
  if passing:
    print('File passed')
  else:
    print('File failed')

  return example_output

def run_code_for_day_custom_input[T : DayCode](day_code: type[T], day_index: int, filename: str) -> T:
  input_file = InputFile(Path(f'data/day{day_index}') / filename)
  daycode = day_code(input_file)

  if daycode.result.exception:
    print(f'Exception: {daycode.result.exception}')
  if daycode.result.part_1_answer:
    print(f'Part 1 answer: {daycode.result.part_1_answer}')
  if daycode.result.part_2_answer:
    print(f'Part 2 answer: {daycode.result.part_2_answer}')

  return daycode

@dataclass(frozen=True)
class DayResults[T : DayCode]:
  example_results: dict[Path, T]
  input_result: Optional[T]

def run_code_for_day_default_files[T : DayCode](day_code: type[T], day_index: int) -> DayResults:
  print()

  examples = get_examples_for_day(day_index)
  passed = 0
  failed = 0
  errored = 0

  example_results = dict[Path, T]()

  for example in examples:
    passing = True
    print(f'For example file {example.filepath.stem}:')
    example_output = day_code(example)
    daycode = example_output.result

    example_results[example.filepath] = example_output

    if daycode.exception:
      print(f'Exception occurred: {daycode.exception}')
      errored += 1
      continue

    if daycode.part_1_answer is not None:
      if example.expected_answer_p1 is not None:
        matches = daycode.part_1_answer == example.expected_answer_p1
        passing &= matches
        print(f'Part 1 answer: {daycode.part_1_answer} / Expected: {example.expected_answer_p1} / Pass: {matches}')
      else:
        print(f'Part 1 answer: {daycode.part_1_answer} / (No expected answer)')

    if daycode.part_2_answer is not None:
      if example.expected_answer_p2 is not None:
        matches = daycode.part_2_answer == example.expected_answer_p2
        passing &= matches
        print(f'Part 2 answer: {daycode.part_2_answer} / Expected: {example.expected_answer_p2} / Pass: {matches}')
      else:
        print(f'Part 2 answer: {daycode.part_2_answer} / (No expected answer)')

    print()
    if passing:
      passed += 1
    else:
      failed += 1

  print()
  print(f'Passed: {passed} / Failed: {failed} / Errored: {errored}')
  print()

  if (failed + errored) > 0:
    print('Failures detected, ending execution.')
    print()
    return DayResults(example_results, None)

  input = get_input_for_day(day_index)
  daycode = day_code(input)

  if daycode.result.exception:
    print(f'Exception: {daycode.result.exception}')
  if daycode.result.part_1_answer:
    print(f'Part 1 answer: {daycode.result.part_1_answer}')
  if daycode.result.part_2_answer:
    print(f'Part 2 answer: {daycode.result.part_2_answer}')

  print()

  return DayResults(example_results, daycode)