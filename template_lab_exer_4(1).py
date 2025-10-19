# ==========================================================
#  GENE SEQUENCE DIVERSITY ANALYZER  —  Student Template
# ==========================================================
#  Course  : Python Programming / COMPROG2 Laboratory
#  Lesson  : Lists, Tuples, Sets, Strings, Loops, Conditionals
#  Purpose : Apply Python collection types to analyze biological data
# ==========================================================

from typing import List, Tuple, Dict, Set

VALID_BASES :Set=("A", "C", "G", "T")

# =========================================================
# Task 1 — Parsing & Normalization
# =========================================================
def parse_samples(lines: List[str]) -> List[Tuple[str, str]]:
    """
    Each line: 'sample_id,sequence'
    - Strip whitespace
    - Skip blanks and lines without commas
    - Uppercase sequences
    - Store as tuples (sample_id, sequence) in a list
    """
    records: List[Tuple[str, str]] = []
    # TODO: Implement parsing logic
    return records


# =========================================================
# Task 2 — Sequence Validation
# =========================================================
def is_valid_seq(seq: str) -> bool:
    """
    Return True if seq:
      - Is not empty
      - Contains only A, C, G, T
    """
    # TODO: Implement using a for loop and conditionals
    # hint: for ch in seq:
    #           if ch not in VALID_BASES: return False
    return False


# =========================================================
# Task 3 — Cleaning Records
# =========================================================
def clean_records(records: List[Tuple[str, str]]) -> Tuple[List[Tuple[str, str]], List[Tuple[int, Tuple[str, str]]]]:
    """
    Separate valid and invalid records.
      cleaned  → list of (sample_id, seq)
      rejected → list of (index, (sample_id, seq))
    """
    cleaned: List[Tuple[str, str]] = []
    rejected: List[Tuple[int, Tuple[str, str]]] = []
    # TODO: Use a for loop with enumerate()
    # if is_valid_seq(seq): append to cleaned
    # else: append (i, rec) to rejected
    return cleaned, rejected


# =========================================================
# Task 4 — Sequence Counting & Uniqueness
# =========================================================
def sequence_counts(cleaned: List[Tuple[str, str]]) -> Dict[str, int]:
    """Return dictionary: sequence -> occurrence count"""
    # TODO: Implement counting with dict.get()
    return {}


def unique_per_sample(cleaned: List[Tuple[str, str]]) -> Dict[str, Set[str]]:
    """Return dict: sample_id -> set of unique sequences"""
    # TODO: Build dictionary of sets per sample
    return {}


def global_unique(cleaned: List[Tuple[str, str]]) -> Set[str]:
    """Return set of all unique sequences"""
    # TODO: Combine all sequences using a set
    return set()


def common_across_all(cleaned: List[Tuple[str, str]]) -> Set[str]:
    """Return set of sequences common to all samples"""
    # TODO: Intersect all per-sample sets
    return set()


# =========================================================
# Task 5 — GC Content Analysis
# =========================================================
def gc_bucket(seq: str) -> str:
    """
    Compute GC% and classify as:
      LOW  (< 40%)
      MED  (40–59.9%)
      HIGH (>= 60%)
    """
    # TODO: Count G and C bases using a loop
    # Calculate percent and classify
    return ""


def gc_distribution(cleaned: List[Tuple[str, str]]) -> Dict[str, int]:
    """Count how many sequences fall into each GC bucket"""
    # TODO: Call gc_bucket for each sequence
    # Maintain counts in {"LOW":0,"MED":0,"HIGH":0}
    return {}


# =========================================================
# Task 6 — K-mer Analysis
# =========================================================
def kmers(seq: str, k: int) -> List[str]:
    """
    Return all contiguous substrings of length k.
    Example: kmers("ATCG", 2) → ["AT", "TC", "CG"]
    """
    # TODO: Use a loop to slice substrings
    return []


def top_kmers_global(cleaned: List[Tuple[str, str]], k: int, n: int) -> List[Tuple[str, int]]:
    """
    Count all k-mers across all sequences and return the
    top N (kmer, count) sorted by:
      1) count descending
      2) kmer ascending
    """
    # TODO: Build dictionary of counts and sort items
    return []


# =========================================================
# Task 7 — Summary Report
# =========================================================
def summary_report(cleaned: List[Tuple[str, str]], k: int, n: int) -> Dict:
    """
    Return dictionary containing:
      "total_records"
      "unique_global_count"
      "common_sequences"
      "gc_distribution"
      "top_kmers"
    """
    # TODO: Combine results from previous functions
    return {}


# =========================================================
# Sample Input for Testing
# =========================================================
def _demo_records() -> List[str]:
    """Example messy input lines for quick testing."""
    return [
        "river_A, ATCGAT",
        "river_A, atcgat  ",
        "river_A, TTGCGA",
        "river_A, ATNGGA",
        "river_B, GCTAGC",
        "river_B, gctagc",
        "river_B, GCTTGC",
        "soil_C ,  ccgatt",
        "soil_C, CCGATC",
        "soil_C, ",
        "badline",
        "river_A, acgt"
    ]


# =========================================================
# Demo / Output Driver
# =========================================================
if __name__ == "__main__":
    print("=== Gene Sequence Diversity Analyzer ===\n")

    # Step 1: Parse and clean
    lines = _demo_records()
    records = parse_samples(lines)
    cleaned, rejected = clean_records(records)

    print(f"Parsed Records: {len(records)}")
    print(f"Valid Records : {len(cleaned)}")
    print(f"Rejected      : {rejected}\n")

    # Step 2: Display intermediate outputs
    print("Sequence Counts:", sequence_counts(cleaned))
    print("Unique per Sample:", unique_per_sample(cleaned))
    print("Global Unique:", global_unique(cleaned))
    print("Common Across All:", common_across_all(cleaned))
    print("GC Distribution:", gc_distribution(cleaned))
    print("\nTop k-mers:", top_kmers_global(cleaned, k=3, n=5))

    # Step 3: Summary Report
    report = summary_report(cleaned, k=3, n=5)
    print("\nSummary Report:")
    for key, val in report.items():
        print(f"  {key} -> {val}")

    print("\n(End of program – complete all TODO sections.)")
