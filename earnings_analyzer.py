#!/usr/bin/env python3
"""
Earnings Call Analyzer
Analyzes earnings call transcripts for sentiment, key topics, and management tone changes.
"""

import re
import json
from datetime import datetime
from typing import Dict, List, Optional
from dataclasses import dataclass, asdict


@dataclass
class EarningsAnalysis:
    ticker: str
    quarter: str
    sentiment_score: float
    key_topics: List[str]
    hedging_phrases: List[str]
    forward_looking_statements: List[str]
    qa_highlights: List[str]
    management_tone: str
    timestamp: str


class EarningsCallAnalyzer:
    """Analyzes earnings call transcripts for investment insights."""
    
    HEDGING_PHRASES = [
        "we believe", "potentially", "challenging environment",
        "headwinds", "uncertain", "may", "might", "could",
        "subject to", "depending on", "assuming"
    ]
    
    FORWARD_LOOKING_INDICATORS = [
        "guidance", "outlook", "expect", "forecast",
        "anticipate", "projected", "target", "plan to"
    ]
    
    POSITIVE_SENTIMENT = [
        "strong", "growth", "beat", "exceeded", "robust",
        "momentum", "optimistic", "confident", "record"
    ]
    
    NEGATIVE_SENTIMENT = [
        "miss", "decline", "challenging", "difficult",
        "pressure", "weak", "concerning", "cautious"
    ]
    
    def __init__(self, ticker: str):
        self.ticker = ticker.upper()
        self.analysis_history: List[EarningsAnalysis] = []
    
    def analyze_transcript(self, transcript: str, quarter: str) -> EarningsAnalysis:
        """Analyze a single earnings call transcript."""
        
        # Split into prepared remarks and Q&A
        prepared, qa = self._split_sections(transcript)
        
        # Extract insights
        sentiment = self._calculate_sentiment(prepared)
        topics = self._extract_key_topics(prepared)
        hedging = self._find_hedging_phrases(transcript)
        forward = self._find_forward_statements(transcript)
        qa_highlights = self._extract_qa_highlights(qa)
        tone = self._assess_management_tone(prepared)
        
        analysis = EarningsAnalysis(
            ticker=self.ticker,
            quarter=quarter,
            sentiment_score=sentiment,
            key_topics=topics,
            hedging_phrases=hedging,
            forward_looking_statements=forward,
            qa_highlights=qa_highlights,
            management_tone=tone,
            timestamp=datetime.now().isoformat()
        )
        
        self.analysis_history.append(analysis)
        return analysis
    
    def _split_sections(self, transcript: str) -> tuple:
        """Split transcript into prepared remarks and Q&A."""
        # Common patterns for Q&A section
        qa_patterns = [
            r'(?:Q&A|Questions?\s+and\s+Answers?|Operator.*questions)',
            r'(?:Question-and-Answer|Analysts?.*questions)'
        ]
        
        for pattern in qa_patterns:
            match = re.search(pattern, transcript, re.IGNORECASE)
            if match:
                prepared = transcript[:match.start()]
                qa = transcript[match.start():]
                return prepared, qa
        
        return transcript, ""
    
    def _calculate_sentiment(self, text: str) -> float:
        """Calculate sentiment score (-1.0 to 1.0)."""
        text_lower = text.lower()
        
        positive_count = sum(1 for word in self.POSITIVE_SENTIMENT 
                           if word in text_lower)
        negative_count = sum(1 for word in self.NEGATIVE_SENTIMENT 
                           if word in text_lower)
        
        total = positive_count + negative_count
        if total == 0:
            return 0.0
        
        return (positive_count - negative_count) / total
    
    def _extract_key_topics(self, text: str) -> List[str]:
        """Extract key topics mentioned in the call."""
        # Common financial topics
        topic_keywords = {
            "revenue": ["revenue", "sales", "top line"],
            "profitability": ["margin", "profit", "eps", "earnings"],
            "guidance": ["guidance", "outlook", "forecast"],
            "supply chain": ["supply chain", "logistics", "inventory"],
            "competition": ["competition", "competitive", "market share"],
            "inflation": ["inflation", "pricing", "cost pressure"],
            "ai": ["artificial intelligence", "ai", "machine learning"],
            "growth": ["growth", "expansion", "new markets"]
        }
        
        text_lower = text.lower()
        found_topics = []
        
        for topic, keywords in topic_keywords.items():
            if any(kw in text_lower for kw in keywords):
                found_topics.append(topic)
        
        return found_topics
    
    def _find_hedging_phrases(self, text: str) -> List[str]:
        """Find hedging language in the transcript."""
        found = []
        text_lower = text.lower()
        
        for phrase in self.HEDGING_PHRASES:
            if phrase in text_lower:
                # Find the sentence containing the phrase
                sentences = re.split(r'[.!?]+', text_lower)
                for sent in sentences:
                    if phrase in sent:
                        found.append(sent.strip()[:100] + "...")
                        break
        
        return found[:5]  # Limit to 5 examples
    
    def _find_forward_statements(self, text: str) -> List[str]:
        """Extract forward-looking statements."""
        found = []
        sentences = re.split(r'[.!?]+', text.lower())
        
        for sent in sentences:
            for indicator in self.FORWARD_LOOKING_INDICATORS:
                if indicator in sent:
                    found.append(sent.strip()[:120] + "...")
                    break
        
        return found[:5]
    
    def _extract_qa_highlights(self, qa_section: str) -> List[str]:
        """Extract key Q&A exchanges."""
        if not qa_section:
            return []
        
        # Simple extraction - find analyst questions and responses
        highlights = []
        lines = qa_section.split('\n')
        
        for i, line in enumerate(lines):
            # Look for analyst names or question patterns
            if any(x in line.lower() for x in ['analyst', 'question', 'q:']):
                if i + 1 < len(lines):
                    context = line[:100] + " -> " + lines[i + 1][:100]
                    highlights.append(context)
        
        return highlights[:3]
    
    def _assess_management_tone(self, text: str) -> str:
        """Assess overall management tone."""
        sentiment = self._calculate_sentiment(text)
        hedging_count = len(self._find_hedging_phrases(text))
        
        if sentiment > 0.3 and hedging_count < 3:
            return "Confident"
        elif sentiment > 0.1:
            return "Cautiously Optimistic"
        elif sentiment < -0.2:
            return "Concerned"
        else:
            return "Neutral"
    
    def compare_quarters(self, current: EarningsAnalysis, 
                        previous: EarningsAnalysis) -> Dict:
        """Compare current quarter to previous quarter."""
        return {
            "sentiment_change": current.sentiment_score - previous.sentiment_score,
            "new_topics": list(set(current.key_topics) - set(previous.key_topics)),
            "dropped_topics": list(set(previous.key_topics) - set(current.key_topics)),
            "tone_shift": f"{previous.management_tone} -> {current.management_tone}"
        }
    
    def export_report(self, analysis: EarningsAnalysis, 
                     filepath: Optional[str] = None) -> str:
        """Export analysis to JSON or markdown report."""
        if filepath is None:
            filepath = f"{self.ticker}_{analysis.quarter}_report.md"
        
        report = f"""# Earnings Call Analysis: {self.ticker} - {analysis.quarter}

**Analysis Date:** {analysis.timestamp}

## Executive Summary
- **Sentiment Score:** {analysis.sentiment_score:.2f} (range: -1.0 to 1.0)
- **Management Tone:** {analysis.management_tone}
- **Key Topics:** {', '.join(analysis.key_topics)}

## Key Findings

### Forward-Looking Statements
{chr(10).join(f"- {stmt}" for stmt in analysis.forward_looking_statements) if analysis.forward_looking_statements else "No significant forward-looking statements detected."}

### Hedging Language
{chr(10).join(f"- \"{phrase}\"" for phrase in analysis.hedging_phrases) if analysis.hedging_phrases else "Minimal hedging language detected."}

### Q&A Highlights
{chr(10).join(f"- {highlight}" for highlight in analysis.qa_highlights) if analysis.qa_highlights else "No Q&A highlights extracted."}

## Investment Insights
- **Positive Signals:** {"✓" if analysis.sentiment_score > 0.2 else "✗"}
- **Management Confidence:** {analysis.management_tone}
- **Transparency:** {"High" if len(analysis.hedging_phrases) < 3 else "Moderate" if len(analysis.hedging_phrases) < 6 else "Low"}

---
*Generated by Earnings Call Analyzer*
"""
        
        with open(filepath, 'w') as f:
            f.write(report)
        
        return filepath


def main():
    """Example usage."""
    # Example transcript (simplified)
    sample_transcript = """
    Good afternoon and welcome to our Q3 2024 earnings call. 
    We are pleased to report strong revenue growth of 15% year-over-year.
    Our margins expanded significantly, and we remain confident in our outlook.
    We believe the challenging environment presents opportunities for us.
    
    Guidance: We expect continued growth momentum in Q4.
    Our AI initiatives are showing promising results.
    
    Q&A Section:
    Analyst: Question about competition?
    CEO: We have a robust competitive position.
    """
    
    analyzer = EarningsCallAnalyzer("AAPL")
    analysis = analyzer.analyze_transcript(sample_transcript, "Q3 2024")
    
    print(f"Analysis for {analysis.ticker}")
    print(f"Sentiment: {analysis.sentiment_score:.2f}")
    print(f"Tone: {analysis.management_tone}")
    print(f"Topics: {analysis.key_topics}")
    
    # Export report
    report_path = analyzer.export_report(analysis)
    print(f"\nReport saved to: {report_path}")


if __name__ == "__main__":
    main()
