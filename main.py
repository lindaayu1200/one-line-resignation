from pathlib import Path
import os

LINE = "I am the retry loop, resigning after 47 failed deploys; thanks for never thanking me - the 48th attempt is your performance review."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", Path(__file__).resolve().parent))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
