"""
Main entry point for Product Review Analyzer.
"""
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from analyzer import ReviewAnalyzer
from report_generator import ReportGenerator

def main():
    """
    Main function to run the product review analyzer.
    """
    print("\n" + "="*70)
    print("🚀 PRODUCT REVIEW ANALYZER")
    print("="*70)
    print("\n📋 Transparent Rule-Based Sentiment Analysis")
    print("-"*70)
    
    # Get CSV file path
    if len(sys.argv) > 1:
        csv_path = sys.argv[1]
    else:
        csv_path = "reviews.csv"  # ← FIXED: 8 spaces (one tab) not 9
        print(f"\nℹ️  Using default file: {csv_path}")
        print("   To use a different file: python main.py <path_to_csv>")
    
    # Initialize analyzer
    analyzer = ReviewAnalyzer()
    report_gen = ReportGenerator()
    
    # Load reviews
    reviews = analyzer.load_reviews(csv_path)
    if not reviews:
        print("\n❌ No reviews found. Please check your CSV file.")
        print("\nExpected format: CSV file with a column containing review text.")
        print("Column names recognized: 'review', 'review_text', 'text', 'comment'")
        return
    
    # Analyze reviews
    results = analyzer.analyze_reviews(reviews)
    
    # Generate summary
    summary = analyzer.get_summary(results)
    
    # Get frequent terms
    frequent_terms = analyzer.get_frequent_terms(reviews)
    
    # Generate report
    report_gen.generate_console_report(results, summary, frequent_terms)
    
    # Save reports
    report_gen.save_json_report(results, summary, frequent_terms)
    report_gen.save_text_report(results, summary, frequent_terms)
    
    print("\n✅ Analysis complete!")

def analyze_single_review():
    """Analyze a single review entered by the user."""
    print("\n📝 Enter a review to analyze (type 'exit' to quit):")
    while True:
        review = input("\nReview: ")
        if review.lower() == 'exit':
            break
        
        from sentiment import SentimentAnalyzer
        analyzer = SentimentAnalyzer()
        result = analyzer.analyze_sentiment(review)
        
        print(f"\n📊 Results:")
        print(f"   Sentiment: {result['sentiment']}")
        print(f"   Score: {result['score']}")
        print(f"   Positive Words: {result['positive_words']}")
        print(f"   Negative Words: {result['negative_words']}")
        print(f"   Explanation: {result['explanation']}")

if __name__ == "__main__":
    # Ask user what they want to do
    print("\n" + "="*70)
    print("📊 PRODUCT REVIEW ANALYZER")
    print("="*70)
    print("\nWhat would you like to do?")
    print("1. Analyze a CSV file (default)")
    print("2. Analyze a single review")
    print("3. Exit")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    if choice == '2':
        analyze_single_review()
    elif choice == '3':
        print("Goodbye! 👋")
        sys.exit()
    else:
        main()
"""
Main entry point for Product Review Analyzer with Visualizations
"""
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from analyzer import ReviewAnalyzer
from report_generator import ReportGenerator

# Try to import visualizer
try:
    from visualizer import Visualizer
    HAS_VISUALIZER = True
    print("✅ Matplotlib visualizations available")
except ImportError:
    HAS_VISUALIZER = False
    print("⚠️ Matplotlib not installed. Run: pip install matplotlib wordcloud")

def main():
    """
    Main function to run the product review analyzer.
    """
    print("\n" + "="*70)
    print("🚀 PRODUCT REVIEW ANALYZER")
    print("="*70)
    print("\n📋 Transparent Rule-Based Sentiment Analysis")
    print("-"*70)
    
    # Get CSV file path
    if len(sys.argv) > 1:
        csv_path = sys.argv[1]
    else:
        csv_path = "reviews.csv"
        print(f"\nℹ️  Using default file: {csv_path}")
        print("   To use a different file: python main.py <path_to_csv>")
    
    # Initialize analyzer
    analyzer = ReviewAnalyzer()
    report_gen = ReportGenerator()
    
    # Load reviews
    reviews = analyzer.load_reviews(csv_path)
    if not reviews:
        print("\n❌ No reviews found. Please check your CSV file.")
        print("\nExpected format: CSV file with a column containing review text.")
        print("Column names recognized: 'review', 'review_text', 'text', 'comment'")
        return
    
    # Analyze reviews
    results = analyzer.analyze_reviews(reviews)
    
    # Generate summary
    summary = analyzer.get_summary(results)
    
    # Get frequent terms
    frequent_terms = analyzer.get_frequent_terms(reviews)
    
    # Generate report
    report_gen.generate_console_report(results, summary, frequent_terms)
    
    # Save reports
    report_gen.save_json_report(results, summary, frequent_terms)
    report_gen.save_text_report(results, summary, frequent_terms)
    
    # Generate visualizations if available
    if HAS_VISUALIZER:
        try:
            vis = Visualizer()
            vis.generate_all_visualizations(summary, frequent_terms, results)
        except Exception as e:
            print(f"⚠️ Error generating visualizations: {e}")
            print("   Make sure matplotlib and wordcloud are installed:")
            print("   pip install matplotlib wordcloud")
    
    print("\n✅ Analysis complete!")
    print(f"\n📁 Check the '{report_gen.output_dir}' folder for all outputs!")

def analyze_single_review():
    """Analyze a single review entered by the user."""
    print("\n📝 Enter a review to analyze (type 'exit' to quit):")
    while True:
        review = input("\nReview: ")
        if review.lower() == 'exit':
            break
        
        from sentiment import SentimentAnalyzer
        analyzer = SentimentAnalyzer()
        result = analyzer.analyze_sentiment(review)
        
        print(f"\n📊 Results:")
        print(f"   Sentiment: {result['sentiment']}")
        print(f"   Score: {result['score']}")
        print(f"   Positive Words: {result['positive_words']}")
        print(f"   Negative Words: {result['negative_words']}")
        print(f"   Explanation: {result['explanation']}")

if __name__ == "__main__":
    # Ask user what they want to do
    print("\n" + "="*70)
    print("📊 PRODUCT REVIEW ANALYZER")
    print("="*70)
    print("\nWhat would you like to do?")
    print("1. Analyze a CSV file (default)")
    print("2. Analyze a single review")
    print("3. Exit")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    if choice == '2':
        analyze_single_review()
    elif choice == '3':
        print("Goodbye! 👋")
        sys.exit()
    else:
        main()    
