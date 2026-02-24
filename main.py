from workflow.graph import run_workflow
import sys


def main():
    print("\n=== Market Multi-Agent System (Gemini Powered) ===")
    print("🔥 Self-Correcting Architecture with Critic Evaluation\n")
    
    # Check for evaluation mode
    if len(sys.argv) > 1 and sys.argv[1] == "--evaluate":
        print("Running evaluation mode...")
        from evaluate import run_evaluation
        run_evaluation()
        return

    query = input("Enter your market question: ").strip()

    if not query:
        print("Query cannot be empty.")
        return

    try:
        result = run_workflow(query, enable_critic=True, retry_on_failure=True)

        print("\n==============================")
        print("� RESEARCH")
        print("==============================")
        print(result.get("research", "No research output."))

        print("\n==============================")
        print("📈 ANALYSIS")
        print("==============================")
        print(result.get("analysis", "No analysis output."))

        print("\n==============================")
        print("💰 DECISION")
        print("==============================")
        print(result.get("decision", "No decision output."))
        
        # Show critic evaluation
        if 'evaluation' in result:
            evaluation = result['evaluation']
            print("\n==============================")
            print("🎯 CRITIC EVALUATION")
            print("==============================")
            print(f"Score: {evaluation['score']}/10")
            print(f"Summary: {evaluation['summary']}")
            
            if evaluation.get('weaknesses'):
                print("\n⚠️ Weaknesses:")
                for w in evaluation['weaknesses']:
                    print(f"  - {w}")
            
            if evaluation.get('recommendations'):
                print("\n💡 Recommendations:")
                for r in evaluation['recommendations']:
                    print(f"  - {r}")

    except Exception as e:
        print("\n[ERROR]")
        print(str(e))


if __name__ == "__main__":
    main()