from pathlib import Path


class RotatingJSONLWriter:
    def __init__(self, base_dir, session_id, prefix="can", max_lines=50000):
        self.base_dir = Path(base_dir)
        self.base_dir.mkdir(parents=True, exist_ok=True)

        self.session_id = session_id
        self.prefix = prefix
        self.max_lines = max_lines

        self.file_index = 1
        self.line_count = 0
        self.file = None
        self.current_path = None

        self._open_new_file()

    def _open_new_file(self):
        if self.file:
            self.file.flush()
            self.file.close()

        self.current_path = self.base_dir / f"{self.session_id}_{self.prefix}_{self.file_index:03d}.jsonl"
        self.file = open(self.current_path, "a", encoding="utf-8")
        self.line_count = 0
        self.file_index += 1

    def write_line(self, line: str):
        if self.line_count >= self.max_lines:
            self._open_new_file()

        self.file.write(line + "\n")
        self.line_count += 1

    def flush(self):
        if self.file:
            self.file.flush()

    def close(self):
        if self.file:
            self.file.flush()
            self.file.close()
            self.file = None
