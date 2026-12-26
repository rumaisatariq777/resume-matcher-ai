
from src.matcher.data_gen import generate_dataset


def test_same_seed_produces_identical_files(tmp_path):

    # Generate dataset for the first time
    first_run = tmp_path / "first"
    generate_dataset(seed=42, output_dir=first_run)

    # Generate dataset for the second time
    second_run = tmp_path / "second"
    generate_dataset(seed=42, output_dir=second_run)

    # Compare all three generated files
    filenames = [
        "candidates.jsonl",
        "jobs.jsonl",
        "outcomes.jsonl"
    ]

    for filename in filenames:

        first_file = (first_run / filename).read_bytes()
        second_file = (second_run / filename).read_bytes()

        assert first_file == second_file


def test_correct_number_of_records(tmp_path):

    output_dir = tmp_path / "dataset"

    generate_dataset(seed=42, output_dir=output_dir)

    assert len((output_dir / "candidates.jsonl").read_text().splitlines()) == 300

    assert len((output_dir / "jobs.jsonl").read_text().splitlines()) == 60

    assert len((output_dir / "outcomes.jsonl").read_text().splitlines()) == 1200
