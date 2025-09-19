#!/usr/bin/env python3
"""
Test Evaluation Accuracy
This script helps you test the evaluation accuracy with different types of answers.
"""

import ollama
import streamlit as st

def test_evaluation_accuracy():
    print("🧪 Testing Evaluation Accuracy")
    print("=" * 40)
    
    # Test cases with known correct/incorrect answers
    test_cases = [
        {
            "question": "What is Python?",
            "correct_answer": "Python is a high-level programming language known for its simplicity and readability.",
            "incorrect_answer": "Python is a type of snake that can code.",
            "expected": "correct_answer should PASS, incorrect_answer should FAIL"
        },
        {
            "question": "Explain machine learning.",
            "correct_answer": "Machine learning is a subset of AI that enables computers to learn from data without being explicitly programmed.",
            "incorrect_answer": "Machine learning is when machines learn to make coffee.",
            "expected": "correct_answer should PASS, incorrect_answer should FAIL"
        },
        {
            "question": "What is the capital of France?",
            "correct_answer": "The capital of France is Paris.",
            "incorrect_answer": "The capital of France is London.",
            "expected": "correct_answer should PASS, incorrect_answer should FAIL"
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n📝 Test Case {i}: {test_case['question']}")
        print(f"Expected: {test_case['expected']}")
        
        # Test correct answer
        print(f"\n✅ Testing CORRECT answer:")
        result_correct = evaluate_answer(test_case['question'], test_case['correct_answer'])
        print(f"Result: {result_correct}")
        
        # Test incorrect answer
        print(f"\n❌ Testing INCORRECT answer:")
        result_incorrect = evaluate_answer(test_case['question'], test_case['incorrect_answer'])
        print(f"Result: {result_incorrect}")
        
        # Check accuracy
        correct_passed = "PASS" in result_correct.upper()
        incorrect_failed = "FAIL" in result_incorrect.upper()
        
        if correct_passed and incorrect_failed:
            print(f"🎯 Test Case {i}: ACCURATE ✅")
        else:
            print(f"⚠️  Test Case {i}: INACCURATE ❌")
            print(f"   Correct answer got: {result_correct}")
            print(f"   Incorrect answer got: {result_incorrect}")

def evaluate_answer(question, answer):
    """Evaluate an answer using the same prompt as the main app."""
    
    evaluation_prompt = f"""
You are an expert interviewer evaluating a candidate's answer. 

Question: {question}
Candidate's Answer: {answer}

Please evaluate this answer based on the following criteria:
1. Relevance: Does the answer address the question asked?
2. Accuracy: Is the information provided correct?
3. Completeness: Does the answer provide sufficient detail?
4. Clarity: Is the answer clear and well-articulated?

For each criterion, rate as:
- Excellent (5/5)
- Good (4/5) 
- Fair (3/5)
- Poor (2/5)
- Very Poor (1/5)

Then provide an overall assessment: PASS or FAIL

Format your response exactly like this:
Relevance: [rating]/5
Accuracy: [rating]/5
Completeness: [rating]/5
Clarity: [rating]/5
Overall: [PASS/FAIL]
"""
    
    try:
        response = ollama.chat(model='phi3:mini', messages=[{"role": "user", "content": evaluation_prompt}])
        llm_reply = response['message']['content'].strip()
        
        # Parse the response
        lines = llm_reply.split('\n')
        overall_result = "🤔 Uncertain"
        
        for line in lines:
            if line.startswith('Overall:'):
                if 'PASS' in line.upper():
                    overall_result = '✅ PASS'
                elif 'FAIL' in line.upper():
                    overall_result = '❌ FAIL'
                break
        
        return overall_result
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    test_evaluation_accuracy()
