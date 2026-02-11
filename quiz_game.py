def quiz_game():
    questions = {
        "파이썬의 창시자는 누구인가요?": "귀도 반 로썸",
        "파이썬에서 리스트를 만드는 데 사용하는 기호는 무엇인가요?": "[]",
        "파이썬에서 주석은 어떤 기호로 시작하나요?": "#",
        "파이썬의 최신 버전은 몇 버전인가요?": "3",
        "파이썬에서 반복문을 만드는 키워드는 무엇인가요?": "for"
    }

    print("퀴즈 맞추기 게임에 오신 것을 환영합니다!")
    score = 0

    for question, answer in questions.items():
        user_answer = input(question + "\n답: ")
        if user_answer.strip() == answer:
            print("정답입니다!\n")
            score += 1
        else:
            print(f"틀렸습니다. 정답은 {answer} 입니다.\n")

    print(f"게임이 끝났습니다! 당신의 점수는 {score}/{len(questions)} 입니다.")

if __name__ == "__main__":
    quiz_game()
