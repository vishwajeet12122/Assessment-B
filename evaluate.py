"""
Evaluation Runner - Tests agent against high-quality questions
"""
import json
from workflow.graph import run_workflow
from memory.feedback_manager import FeedbackManager

def run_evaluation():
    """Run all test questions and generate report"""
    
    with open('test_questions.json', 'r') as f:
        data = json.load(f)
    
    questions = data['evaluation_questions']
    results = []
    
    print("🔥 EVALUATION MODE - Testing Market Agent\n")
    print("=" * 80)
    
    for q in questions:
        print(f"\n📋 Question {q['id']}: {q['category']}")
        print(f"Tests: {', '.join(q['tests'])}")
        print(f"\nQuery: {q['question']}\n")
        print("-" * 80)
        
        # Run workflow with critic
        state = run_workflow(q['question'], enable_critic=True, retry_on_failure=True)
        
        evaluation = state.get('evaluation', {})
        score = evaluation.get('score', 0)
        
        print(f"\n✅ CRITIC SCORE: {score}/10")
        print(f"Summary: {evaluation.get('summary', 'N/A')}")
        
        if evaluation.get('weaknesses'):
            print("\n⚠️ Weaknesses:")
            for w in evaluation['weaknesses']:
                print(f"  - {w}")
        
        if evaluation.get('recommendations'):
            print("\n💡 Recommendations:")
            for r in evaluation['recommendations']:
                print(f"  - {r}")
        
        print("\n" + "=" * 80)
        
        results.append({
            'question_id': q['id'],
            'category': q['category'],
            'score': score,
            'evaluation': evaluation
        })
    
    # Summary
    avg_score = sum(r['score'] for r in results) / len(results)
    print(f"\n📊 OVERALL AVERAGE SCORE: {avg_score:.1f}/10")
    
    passed = sum(1 for r in results if r['score'] >= 7)
    print(f"✅ Passed (≥7): {passed}/{len(results)}")
    print(f"❌ Failed (<7): {len(results) - passed}/{len(results)}")
    
    # Save results
    with open('evaluation_results.json', 'w') as f:
        json.dump({
            'average_score': avg_score,
            'results': results
        }, f, indent=2)
    
    print("\n💾 Results saved to evaluation_results.json")
    
    # Show common weaknesses
    feedback_manager = FeedbackManager()
    common_weaknesses = feedback_manager.get_common_weaknesses()
    
    if common_weaknesses:
        print("\n🔍 Most Common Weaknesses:")
        for i, weakness in enumerate(common_weaknesses, 1):
            print(f"{i}. {weakness}")

if __name__ == "__main__":
    run_evaluation()
