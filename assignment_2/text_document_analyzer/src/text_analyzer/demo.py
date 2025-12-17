from pathlib import Path

from text_analyzer.text_reader import TextReader
from text_analyzer.word_counter import WordCounter
from text_analyzer.statistics_report import StatisticsReport


def main():
    base_dir = Path(__file__).resolve().parents[2]
    input_file = base_dir / "data" / "sample_text_500_words.txt"
    output_file = base_dir / "output_report.txt"

    reader = TextReader()
    counter = WordCounter()

    # Step 1: Read & normalize text
    normalized_text = reader.read_and_normalize(input_file)

    # Step 2: Count word frequencies
    freq_map = counter.analyze(normalized_text)

    # Step 3: Generate statistics
    report = StatisticsReport(freq_map)

    # Step 4: Show results
    print("Top 10 words:")
    for word, count in counter.getTopNWords(freq_map, 10):
        print(f"{word}: {count}")

    print("\nSummary:")
    print("Total words:", report.total_word_count())
    print("Unique words:", report.unique_word_count())
    print("Average word length:", f"{report.average_word_length():.2f}")
    print("Longest word:", report.longest_word())
    print("Most frequent word:", report.most_frequent_word())

    # Step 5: Export report
    text_report = report.format_report(
        top_words=counter.getTopNWords(freq_map, 10)
    )
    report.exportReport(output_file, text_report)

    print(f"\nReport exported to: {output_file}")


if __name__ == "__main__":
    main()
