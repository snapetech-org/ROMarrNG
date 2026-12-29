from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_batch_build_installs_the_hash_locked_fuzzer_dependencies():
    script = (ROOT / ".clusterfuzzlite" / "build.sh").read_text(encoding="utf-8")
    normalized = " ".join(script.replace("\\\n", " ").split())
    install = (
        "python3 -m pip install --isolated --no-cache-dir "
        "--index-url https://pypi.org/simple --require-hashes "
        "--only-binary=:all: -r fuzz/cflite-runtime.txt"
    )
    assert install in normalized
    assert normalized.index(install) < normalized.index("compile_python_fuzzer")
    cflite_lock = (ROOT / "fuzz" / "cflite-runtime.txt").read_text(encoding="utf-8")
    assert "requests==2.34.2" in cflite_lock
    assert "atheris==" not in cflite_lock
