"""
Report generation module for creating formatted output.
"""
from datetime import datetime
from typing import Dict, List
from prettytable import PrettyTable
import json
import os

class ReportGenerator:
    """
    Generates formatted reports from analysis results.
    """
    
    def __init__(self):
        self.output_dir = "outputs"
        os.makedirs(self.output_dir, exist_ok=True)
    
    def generate_console_report(self, results: List[Dict], summary: Dict, 
                              frequent_terms: Dict):
        """
        Generate and print a formatted console report.
        """
        print("\n" + "="*70)
        print("📊 PRODUCT REVIEW ANALYSIS REPORT")
        print("="*70)
        print(f"📅 Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"📝 Total Reviews Analyzed: {summary['total']}")
        print("-"*70)
        
        # Sentiment Summary
        print("\n🎯 SENTIMENT SUMMARY")
        print("-"*40)
        table = PrettyTable()
        table.field_names = ["Sentiment", "Count", "Percentage"]
        table.align["Sentiment"] = "l"
        
        for sentiment in ['Positive', 'Negative', 'Neutral']:
            count = summary[sentiment.lower()]
            percentage = summary[f'{sentiment.lower()}_percentage']
            emoji = '😊' if sentiment == 'Positive' else '😞' if sentiment == 'Negative' else '😐'
            table.add_row([f"{emoji} {sentiment}", count, f"{percentage:.1f}%"])
        
        print(table)
        
        # Frequent Terms
        print("\n🔤 TOP FREQUENT TERMS")
        print("-"*40)
        if frequent_terms and frequent_terms.get('top_words'):
            freq_table = PrettyTable()
            freq_table.field_names = ["Rank", "Word", "Frequency"]
            freq_table.align["Word"] = "l"
            
            for rank, (word, count) in enumerate(frequent_terms['top_words'][:15], 1):
                freq_table.add_row([rank, word, count])
            print(freq_table)
        
        # Sample Reviews
        print("\n📝 SAMPLE REVIEWS BY SENTIMENT")
        print("-"*40)
        sentiment_samples = {'Positive': [], 'Negative': [], 'Neutral': []}
        for result in results:
            if len(sentiment_samples[result['sentiment']]) < 3:
                sentiment_samples[result['sentiment']].append(result)
        
        for sentiment, samples in sentiment_samples.items():
            if samples:
                emoji = '😊' if sentiment == 'Positive' else '😞' if sentiment == 'Negative' else '😐'
                print(f"\n{emoji} {sentiment} Reviews:")
                for sample in samples:
                    text = sample['review_text'][:100] + "..." if len(sample['review_text']) > 100 else sample['review_text']
                    print(f"  • {text}")
                    print(f"    Score: {sample['sentiment_score']:.2f} | {sample['explanation'][:100]}...")
        
        print("\n" + "="*70)
    
    def save_json_report(self, results: List[Dict], summary: Dict, 
                        frequent_terms: Dict, filename: str = "analysis_report.json"):
        """
        Save analysis results as JSON file.
        """
        report = {
            'generated_at': datetime.now().isoformat(),
            'summary': summary,
            'frequent_terms': frequent_terms,
            'detailed_results': results
        }
        
        filepath = os.path.join(self.output_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        
        print(f"📄 JSON report saved to: {filepath}")
        return filepath
    
    def save_text_report(self, results: List[Dict], summary: Dict, 
                        frequent_terms: Dict, filename: str = "analysis_report.txt"):
        """
        Save analysis results as text file.
        """
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("PRODUCT REVIEW ANALYSIS REPORT\n")
            f.write("="*70 + "\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total Reviews: {summary['total']}\n")
            f.write("-"*70 + "\n\n")
            
            # Sentiment Summary
            f.write("SENTIMENT SUMMARY\n")
            f.write("-"*40 + "\n")
            for sentiment in ['Positive', 'Negative', 'Neutral']:
                count = summary[sentiment.lower()]
                percentage = summary[f'{sentiment.lower()}_percentage']
                f.write(f"{sentiment}: {count} ({percentage:.1f}%)\n")
            
            # Frequent Terms
            f.write("\n\nTOP FREQUENT TERMS\n")
            f.write("-"*40 + "\n")
            if frequent_terms and frequent_terms.get('top_words'):
                for rank, (word, count) in enumerate(frequent_terms['top_words'][:20], 1):
                    f.write(f"{rank:2d}. {word:15s} - {count} occurrences\n")
            
            # Detailed Results
            f.write("\n\nDETAILED REVIEW ANALYSIS\n")
            f.write("-"*40 + "\n")
            for result in results:
                f.write(f"\nReview #{result['review_id']}\n")
                f.write(f"Text: {result['review_text'][:150]}...\n")
                f.write(f"Sentiment: {result['sentiment']} (Score: {result['sentiment_score']:.2f})\n")
                f.write(f"Explanation: {result['explanation']}\n")
                f.write("-"*40 + "\n")
        
        print(f"📄 Text report saved to: {filepath}")
        return filepath
