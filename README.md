# Earnings Call Analyzer

A Python tool that analyzes earnings call transcripts for investment insights. Extracts sentiment shifts, key topics, forward-looking language, and management tone changes over time.

## Features

- 📊 **Sentiment Analysis** - Calculates sentiment score (-1.0 to 1.0) from earnings calls
- 🎯 **Topic Extraction** - Identifies key discussion topics (revenue, AI, competition, etc.)
- 🚩 **Hedging Language Detection** - Flags cautious phrases ("we believe", "potentially", etc.)
- 🔮 **Forward-Looking Statements** - Extracts guidance and outlook statements
- 🎭 **Management Tone Assessment** - Evaluates confidence level of executives
- 📈 **Quarter-over-Quarter Comparison** - Tracks changes between earnings calls
- 📝 **Report Generation** - Exports analysis as Markdown reports

## Installation

```bash
pip install earnings-call-analyzer
```

Or clone and install locally:

```bash
git clone https://github.com/yourusername/earnings-call-analyzer.git
cd earnings-call-analyzer
pip install -r requirements.txt
```

## Usage

### Basic Usage

```python
from earnings_analyzer import EarningsCallAnalyzer

# Initialize analyzer for a stock
analyzer = EarningsCallAnalyzer("AAPL")

# Analyze a transcript
with open("aapl_q3_2024_transcript.txt", "r") as f:
    transcript = f.read()

analysis = analyzer.analyze_transcript(transcript, "Q3 2024")

# Print results
print(f"Sentiment: {analysis.sentiment_score}")
print(f"Tone: {analysis.management_tone}")
print(f"Topics: {analysis.key_topics}")

# Export report
analyzer.export_report(analysis, "aapl_report.md")
```

### CLI Usage (Future)

```bash
# Analyze a single quarter
earnings AAPL --quarters 4

# Compare multiple companies
earnings AAPL MSFT GOOG --compare

# Export report
earnings AAPL --export report.md
```

## Why It's Valuable

- **Hedge funds pay for this exact analysis** - Transcripts are public but painful to read manually
- **Patterns in language often precede stock moves** - Detect tone shifts before the market
- **Great NLP learning project** - Real-world financial text analysis

## Roadmap

- [ ] SEC EDGAR integration for automatic transcript fetching
- [ ] Web scraping for Seeking Alpha / Motley Fool
- [ ] Full CLI with Typer + Rich
- [ ] Sentiment trend visualization
- [ ] Multi-quarter comparison dashboard

## License

MIT

## Contributing

Contributions welcome! This is a learning project - feel free to fork and improve.
