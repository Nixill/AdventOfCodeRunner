from io import StringIO
from pathlib import Path
from typing import Iterable

class InputFile():
  filepath: Path
  data: str
  stream: StringIO

  process_p1: bool = True
  process_p2: bool = True

  def __init__(self, filepath: Path,
      process_p1: bool = True,
      process_p2: bool = True,):
    self.filepath = filepath
    self.data = filepath.read_text()
    self.stream = StringIO(self.data)
    self.process_p1 = process_p1
    self.process_p2 = process_p2

  def next_line(self) -> str:
    '''
    One single line from the input stream. Does not include line termination characters.

    For example, the file

    ```
    one
    two
    three

    four
    five
    six
    ```

    returns `'one'` and moves the cursor to `two`.
    '''
    return self.stream.readline().rstrip('\r\n')

  def lines_until_empty(self) -> Iterable[str]:
    '''
    Iterable of all remaining lines until an empty line is reached. Does not include line
    termination characters, nor the empty line on the end. The pointer is placed at the start of
    the line after the empty line.

    For example, the file

    ```
    one
    two
    three

    four
    five
    six
    ```

    returns `['one', 'two', 'three']` and moves the cursor to `four`.
    '''
    while True:
      line = self.stream.readline().rstrip('\r\n')
      if line:
        yield line
      else:
        return

  def all_lines(self) -> Iterable[str]:
    '''
    Iterable of all remaining lines. If the file ends with an empty line, that line is skipped.

    For example, the file

    ```
    one
    two
    three

    four
    five
    six
    ```

    returns `['one', 'two', 'three', '', 'four', 'five', 'six']` and moves the cursor to the end.
    '''
    while True:
      line = self.stream.readline()
      if line:
        yield line.rstrip('\r\n')
      else:
        return

  def content_until_empty(self) -> str:
    '''
    All content up to, but not including, the next empty line. The pointer is placed at the start
    of the next line after the empty line.

    For example, the file

    ```
    one
    two
    three

    four
    five
    six
    ```

    returns `'one\\ntwo\\nthree'` and moves the cursor to `four`.
    '''
    output = ''
    while True:
      line = self.stream.readline()
      if line.rstrip('\r\n'):
        output += line
      else:
        return output.rstrip('\r\n')

  def all_remaining_content(self) -> str:
    '''
    All remaining content in the file. If the file ends with an empty line, it is stripped.

    For example, the file

    ```
    one
    two
    three

    four
    five
    six
    ```

    returns `'one\\ntwo\\nthree\\n\\nfour\\nfive\\nsix'` and moves the cursor to the end.
    '''
    return self.stream.read().rstrip('\r\n')

  def block_iterable(self) -> Iterable[str]:
    '''
    Iterator over remaining blocks of content. A "block" is one or more non-blank lines of content
    followed by either EOF or a blank line (which is not included in the block).

    For example, the file

    ```
    one
    two
    three

    four
    five
    six
    ```

    returns `['one\\ntwo\\nthree', 'four\\nfive\\nsix']` and moves the cursor to the end.
    '''
    while True:
      block = self.content_until_empty()
      if block:
        yield block
      else:
        return

  def block_lines_iterable(self) -> Iterable[Iterable[str]]:
    '''
    Iterator over remaining blocks of content, where each block is presented as a list of lines. A
    "block" is one or more non-blank lines of content followed by either EOF or a blank line (which
    is not included in the block).

    For example, the file

    ```
    one
    two
    three

    four
    five
    six
    ```

    returns `[['one', 'two', 'three'], ['four', 'five', 'six']]` and moves the cursor to the end.
    '''
    while True:
      block = list(self.lines_until_empty())
      if block:
        yield block
      else:
        return

  def __hash__(self): return self.filepath.__hash__()
  def __eq__(self, other): return self.filepath.__eq__(other)

class ExampleFile(InputFile):
  expected_answer_p1: int | str | None = None
  expected_answer_p2: int | str | None = None

  def __init__(
      self,
      filepath: Path,
  ):
    super().__init__(filepath)
    answer_1 = self.next_line()
    if answer_1:
      if answer_1.upper() == '\\SKIP':
        self.process_p1 = False
      else:
        try:
          self.expected_answer_p1 = int(answer_1)
        except ValueError:
          self.expected_answer_p1 = answer_1

    answer_2 = self.next_line()
    if answer_2:
      if answer_2.upper() == '\\SKIP':
        self.process_p2 = False
      else:
        try:
          self.expected_answer_p2 = int(answer_2)
        except ValueError:
          self.expected_answer_p2 = answer_2

