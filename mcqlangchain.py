import os
import json
from datetime import datetime
from typing import List, Optional
from dotenv import load_dotenv
import os

from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

#Load environment variables
load_dotenv(".env", override=True)

# Verify API key
api_key = os.getenv("OPEΝΑΙ_API_KEY")

if not api_key:
	raise ValueError(
		"OPENAI_API_KEY not found. Please check your .env file"
	)

# Initialize LLM
llm = ChatOpenAI(
	model="gpt-40-mini",
	temperature=0.4,
	api_key=api_key
)

#data models

class MCQ(BaseModel):
	question: str
	options: List[str] = Field(description="Exactly 4 options in format A) ... B) ... etc")
	correct_option: str Field(description="Only the letter, e.g. "C"")
	explanation: str

class ConceptQuiz(BaseModel):
	concept: str
	difficulty: str
	questions: List[MCQ]


#Prompt
quiz_prompt = ChatPromptTemplate.from_template(
	"""You are an expert examiner creating high-quality multiple-choice questions
for students learning about AI Agents and LangChain.

Concept: {topic}
Difficulty: {difficulty}
Number of questions: {num_questions}

Difficulty guidelines:
- Easy - Focus on definitions and basic understanding
- Medium - Focus on how things work and practical understanding
- Hard - Focus on comparisons, edge cases, deeper reasoning, and application

Rules:
- Create exactly (num_questions) questions
- Each question must have exactly 4 options written as:
  A) ...
  B) ...
  C) ...
  D) ...
- Only one correct answer
- Make wrong options believable
- Keep language clear
- Explanation should be concise but useful (1-3 sentences)

Return structured data only. """

quiz_chain = quiz_prompt | llm.width_structured_output(ConceptQuiz)

#Avaiable concepts
ALL CONCEPTS = [
    "What is an AI Agent?",
    "ReAct pattern",
    "Difference between LLM and AI Agent",
    "LangChain tools",
    "Short-term vs Long-term memory in agents",
]

def clear_screen():
	os.system("cls" if os.name = "nt" else "clear")

def print_header(title: str):
	print("\n" + "=" 78)
	print(f" {title}")
	print("=" * 78)

	def choose_difficulty() -> str:
		print("\nSelect Difficulty:")
		print("1. Easy")
		print("2. Medium")
		print("3. Hard")
		print("4. Mixed (different difficulty per concept)")

		mapping = {"1": "Easy", "2": "Medium", "3": "Hard", "4": "Mixed"}
		while True:
			choice = input("\nEnter choivr (1-4): ").strip()
			if choice in mapping:
				return mapping[choice] #mapping[1]:- easy
			print("Invalid input. Try again.")

def choose_concepts() -> List[str]:
	print("\nAvailable Concepts:")
	for i, concept in enumerate(ALL_CONCEPTS, 1):
		print(f"{i}, {concept}")
	print(f"{len(ALL_CONCEPTS+1)}. All concepts")

	whileTrue:
	raw = input("\nEnter numbers seperated by comma (e.g. 1,3,5) or just 6 for all: ").strip()
	try:
		if raw == str(len(ALL_CONCEPTS) + 1):
			return ALL_CONCEPTS.copy()

		indices = [int(x.strip()) for x in raw.split(",")]
		selected = []
		for idx in indices:
			if 1 <= idx <= len(ALL_CONCEPTS):
				selected.append(ALL_CONCEPTS[idx - 1])

		if selected:
			return selected
	except ValueError:
		pass
	print("Invalid selection. Try again.")

def get_num_questions() -> int:
	while True:
		try:
			num = int(input("\nHow many questions per concept? (recommended 2-4): ").strip())
			if 1 <= num <= 6:
				return num 
			print("Please enter a number between 1 and 6")
		except ValueError:
			print("Please enter a valid number.")

def generate_quizzes(concepts: List[str], difficulty: str, num_questions: int):
	quizzes = []
	print("\nGenerating quizzes... Please wait.\n")

	for concept in concepts:
		current_diff = choose_difficulty
		if difficulty == "Mixed":
			#Simple rotation for mixed mode
			current_diff = ["Easy", "Medium", "Hard"][len(quizzes) % 3]

		quiz = quiz_chain.invoke({
			"topic": concept,
			"difficulty": current_diff,
			"num_questions": num_questions 
			})
		quizzes.append(quiz)
		print(f" {concept} {current_diff}")

def take_quiz(quizzes, List[ConceptQuiz]):
	score = 0
	total = 0
	wrong_answers = []

	print_header("QUIZ STARTED")

	for q_idx, quiz in enumerate(quizzes, 1):
		print(f"\n  Concept {q_idx}/{len(quizzes)}: {quiz_concept}")
		print (f" Difficulty: {quiz.difficulty}")
		print("-" * 60)

		for i, question in enumerate(quiz.questions, 1):
			total += 1
			print(f"\nQuestion (i):")
			print(question.question)
			print()
			for opt in question.options:
				print(f" (opt)")

			while True:
				ans = input("\nYour answer (A/B/C/D): ").strip().upper()
				if ans in ["A", "B", "C", "D"]:
					break
				print("Please enter A, B, C or D only.")

			correct = question.correct_option.upper()
			if ans == correct:
				score += 1
				print(" Correct!")
		else:
			print(f" Incorrect. Correct answer: (correct)")
			wrong_answers.append({
				"concept": quiz.concept,
				"question": question.question,
				"your_answer": ans,
				"correct_answer": correct,
				"explanation": question.explanation
			})

		print(f"Explanation: {question.explanation}")
		print("-" * 60)

	return score, total, wrong_answers

def show_results(score: int, total: int, wrong_answer: list, difficulty: str):
	percentage = (score / total) * 100 if total > 0 else 0

	print_header("FINAL RESULTS")
	print(f"Difficulty Mode : {difficulty}")
	print(f"Score : {score}/{total}")
	print(f"Percentage : {percentage:.f}%")

		if percentage >= 90:
			print("Performance : Excellent")\
		elif percentage >= 75:
			print("Performance :  Good")
		elif percentage >= 60:
			print("Performance : Average")
		else:
			print("Performance : Needs Improvement")

			if wrong_answers:
				print("\n" + "-" * 70)
				print("REVIEW OF WRONG ANSWERS:")
				print("-" * 70)
				for i, item in enumerate (wrong_answers, 1):
					print(f"\n(i). Concept: {item['concept']}")
					print(f" Q: (item['question']}")
					print(f" Your Answer : {item['your_answer']}")
					print(f" Correct Answer: {item['correct_answer']}")
					print(f" Explanation : {item['explanation']}")
				else:
					print("\n Perfect score! No wrong answers.")

				return {
				"timestamp": datetime.now().isoformat(),
				"difficulty": difficulty,
				"score": score,
				"total": total,
				"percentage": percentage,
				"wrong_answers": wrong_answers
}