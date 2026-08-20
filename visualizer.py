"""
Visualization Module for Product Review Analyzer
"""
import matplotlib.pyplot as plt
import os
import numpy as np

class Visualizer:
    def __init__(self):
        self.output_dir = "outputs"
        os.makedirs(self.output_dir, exist_ok=True)
    
    def create_sentiment_pie_chart(self, summary):
        """Create pie chart showing sentiment distribution"""
        labels = ['Positive', 'Negative', 'Neutral']
        sizes = [summary['positive'], summary['negative'], summary['neutral']]
        colors = ['#4CAF50', '#f44336', '#FFC107']
        
        plt.figure(figsize=(8, 8))
        plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%',
                startangle=90, explode=(0.05, 0.05, 0.05), shadow=True)
        plt.title('Sentiment Distribution', fontsize=16, fontweight='bold')
        
        filepath = os.path.join(self.output_dir, 'sentiment_pie_chart.png')
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"✅ Pie chart saved: {filepath}")
        return filepath
    
    def create_sentiment_bar_chart(self, summary):
        """Create bar chart showing sentiment counts"""
        sentiments = ['Positive', 'Negative', 'Neutral']
        counts = [summary['positive'], summary['negative'], summary['neutral']]
        colors = ['#4CAF50', '#f44336', '#FFC107']
        
        plt.figure(figsize=(8, 6))
        bars = plt.bar(sentiments, counts, color=colors, edgecolor='black', linewidth=1.5)
        
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                    f'{int(height)}', ha='center', va='bottom', fontweight='bold', fontsize=14)
        
        plt.title('Sentiment Counts', fontsize=16, fontweight='bold')
        plt.ylabel('Number of Reviews', fontsize=12)
        plt.grid(axis='y', alpha=0.3)
        
        filepath = os.path.join(self.output_dir, 'sentiment_bar_chart.png')
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"✅ Bar chart saved: {filepath}")
        return filepath
    
    def create_frequent_terms_chart(self, frequent_terms, n=10):
        """Create horizontal bar chart of frequent terms"""
        top_words = frequent_terms['top_words'][:n]
        words = [word for word, count in top_words]
        counts = [count for word, count in top_words]
        
        plt.figure(figsize=(10, 6))
        plt.barh(words, counts, color='steelblue', edgecolor='black', linewidth=1)
        
        for i, (word, count) in enumerate(top_words):
            plt.text(count + 0.1, i, f'{count}', va='center', fontweight='bold')
        
        plt.title(f'Top {n} Most Frequent Terms', fontsize=16, fontweight='bold')
        plt.xlabel('Frequency', fontsize=12)
        plt.grid(axis='x', alpha=0.3)
        
        filepath = os.path.join(self.output_dir, 'frequent_terms_chart.png')
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"✅ Terms chart saved: {filepath}")
        return filepath
    
    def create_sentiment_histogram(self, results):
        """Create histogram of sentiment scores"""
        scores = [result['sentiment_score'] for result in results]
        
        plt.figure(figsize=(10, 6))
        n, bins, patches = plt.hist(scores, bins=15, edgecolor='black', alpha=0.7)
        
        # Color bins by sentiment
        for patch, bin_edge in zip(patches, bins[:-1]):
            if bin_edge > 0.5:
                patch.set_facecolor('#4CAF50')  # Positive
            elif bin_edge < -0.5:
                patch.set_facecolor('#f44336')  # Negative
            else:
                patch.set_facecolor('#FFC107')  # Neutral
        
        plt.axvline(x=0.5, color='green', linestyle='--', linewidth=2, 
                   label='Positive Threshold')
        plt.axvline(x=-0.5, color='red', linestyle='--', linewidth=2,
                   label='Negative Threshold')
        
        plt.title('Sentiment Score Distribution', fontsize=16, fontweight='bold')
        plt.xlabel('Sentiment Score', fontsize=12)
        plt.ylabel('Number of Reviews', fontsize=12)
        plt.legend()
        plt.grid(axis='y', alpha=0.3)
        
        filepath = os.path.join(self.output_dir, 'sentiment_histogram.png')
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"✅ Histogram saved: {filepath}")
        return filepath
    
    def generate_all(self, summary, frequent_terms, results):
        """Generate all visualizations"""
        print("\n📊 Generating visualizations...")
        print("-" * 40)
        self.create_sentiment_pie_chart(summary)
        self.create_sentiment_bar_chart(summary)
        self.create_frequent_terms_chart(frequent_terms)
        self.create_sentiment_histogram(results)
        print("\n✅ All visualizations saved to 'outputs' folder!")
