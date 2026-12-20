import os
import sys
from pathlib import Path


TEXT = r"""// Kept the first mug, binned the copies. Same here.
import f from'fs';for(const n of f.readdirSync('/input')){const t=f.readFileSync('/input/'+n,'utf8').split('\n');t.at(-1)||t.pop();f.writeFileSync('/output/'+n.slice(0,-2)+'out',[...new Set(t)].join('\n')+'\n')}"""


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")))


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
