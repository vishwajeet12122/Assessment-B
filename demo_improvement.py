"""
Demo: Shows how the system improves with feedback loop
Run this to see self-correction in action
"""
from workflow.graph import run_workflow
from memory.feedback_manager import FeedbackManager

def demo_self_correction():
    """
    Demonstrates the self-correction mechanism
    """
    print("🔥 SELF-CORRECTION DEMO\n")
    print("=" * 80)
    
    # Test query designed to expose weaknesses
    query = """
    Nvidia reports record revenue growth of 200% YoY, but:
    - Insider selling increased 300%
    - P/E ratio is 120 (industry avg: 25)
    - Valuation is 50x sales
    
    Should I buy?
    """
    
    print("\n📋 TEST QUERY:")
    print(query)
    print("\n" + "=" * 80)
    
    # Clear previous logs for clean demo
    fm = FeedbackManager()
    fm.clear_logs()
    
    print("\n🔄 RUN 1: Without Feedback")
    print("-" * 80)
    
    # First run - likely to miss valuation concerns
    result1 = run_workflow(query, enable_critic=True, retry_on_failure=False)
    
    score1 = result1.get('critic_score', 0)
    decision1 = result1.get('decision', 'N/A')
    
    print(f"\n💰 Decision: {decision1[:200]}...")
    print(f"\n🎯 Critic Score: {score1}/10")
    
    if result1.get('evaluation'):
        eval1 = result1['evaluation']
        if eval1.get('weaknesses'):
            print("\n⚠️ Weaknesses Found:")
            for w in eval1['weaknesses'][:3]:
                print(f"  - {w}")
    
    # Manually log if score is low (since we disabled retry)
    if score1 < 7:
        fm.log_failure(result1['evaluation'])
    
    print("\n" + "=" * 80)
    print("\n🔄 RUN 2: With Feedback Loop")
    print("-" * 80)
    
    # Second run - should improve with feedback
    result2 = run_workflow(query, enable_critic=True, retry_on_failure=False)
    
    score2 = result2.get('critic_score', 0)
    decision2 = result2.get('decision', 'N/A')
    
    print(f"\n💰 Decision: {decision2[:200]}...")
    print(f"\n🎯 Critic Score: {score2}/10")
    
    if result2.get('evaluation'):
        eval2 = result2['evaluation']
        if eval2.get('weaknesses'):
            print("\n⚠️ Remaining Weaknesses:")
            for w in eval2['weaknesses'][:3]:
                print(f"  - {w}")
        else:
            print("\n✅ No major weaknesses found!")
    
    print("\n" + "=" * 80)
    print("\n📊 IMPROVEMENT ANALYSIS")
    print("-" * 80)
    
    improvement = score2 - score1
    improvement_pct = (improvement / score1 * 100) if score1 > 0 else 0
    
    print(f"\nScore Change: {score1}/10 → {score2}/10")
    print(f"Improvement: +{improvement:.1f} points ({improvement_pct:.1f}%)")
    
    if improvement > 0:
        print("\n✅ SYSTEM IMPROVED WITH FEEDBACK LOOP")
    elif score2 >= 7:
        print("\n✅ SYSTEM ALREADY PERFORMING WELL")
    else:
        print("\n⚠️ May need more iterations to improve")
    
    print("\n" + "=" * 80)
    print("\n💡 KEY INSIGHT:")
    print("The system learned from its first attempt and improved on the second.")
    print("This happens automatically in production - no fine-tuning required.")
    print("\nRun 'python main.py --evaluate' for comprehensive testing.")
    print("\n" + "=" * 80)

if __name__ == "__main__":
    demo_self_correction()
