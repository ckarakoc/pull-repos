from pathlib import Path
import subprocess


def is_git_repo(path: Path) -> bool:
    return (path / ".git").is_dir()


def git_pull(path: Path):
    print(f"\n📁 {path}")
    try:
        result = subprocess.run(
            ["git", "-C", str(path), "pull"], capture_output=True, text=True
        )
        print(result.stdout.strip())
        if result.stderr:
            print("⚠️", result.stderr.strip())
    except Exception as e:
        print(f"❌ Error: {e}")


def find_and_pull_repos(base_dir: Path):
    for path in base_dir.iterdir():
        if path.is_dir() and is_git_repo(path):
            git_pull(path)


def main():
    find_and_pull_repos(Path.cwd())


if __name__ == "__main__":
    main()
