subjects = ['국어', '수학', '영어']
empty = []
print(subjects)
print(len(subjects))  # 3

subjects = ['국어', '수학', '영어']
print(subjects[0])   # 국어
print(subjects[-1])  # 영어
subjects[1] = '정보'
print(subjects)      # ['국어', '정보', '영어']

numbers = [10, 20, 30, 40, 50]
print(numbers[1:4])  # [20, 30, 40]
print(numbers[:2])   # [10, 20]
print(numbers[3:])   # [40, 50]

subjects = ['국어', '수학']
subjects.append('영어')
subjects.insert(1, '정보')
subjects.extend(['과학', '체육'])
print(subjects)
# ['국어', '정보', '수학', '영어', '과학', '체육']

numbers = [10, 20, 10, 30]
numbers.remove(10)       # 첫 10만 삭제
last = numbers.pop()     # 마지막 값 30을 꺼냄
print(last)              # 30
print(numbers)           # [20, 10]
first = numbers.pop(0)   # 위치 0의 값 20을 꺼냄
del numbers[0]          # 남은 10 삭제
print(numbers)           # []

numbers = [30, 10, 20]
ordered = sorted(numbers)
print(ordered)                  # [10, 20, 30]
print(numbers)                  # [30, 10, 20]
result = numbers.sort()
print(numbers)                  # [10, 20, 30]
print(result)                   # None
numbers.sort(reverse=True)
print(numbers)                  # [30, 20, 10]

scores = {'국어': 90, '수학': 80}
empty = {}
print(scores['국어'])   # 90
print('수학' in scores) # True, 키가 있는지 확인

scores = {'국어': 90, '수학': 80}
scores['영어'] = 85      # 새 항목 추가
scores['수학'] = 95      # 기존 값 수정
del scores['영어']       # 키로 삭제
value = scores.pop('국어')
print(value)             # 90
print(scores)            # {'수학': 95}

menu = {'김밥': 3000, '우동': 5000}
print(list(menu.keys()))    # ['김밥', '우동']
print(list(menu.values()))  # [3000, 5000]
print(list(menu.items()))   # [('김밥', 3000), ('우동', 5000)]

for name, price in menu.items():
    print(name, price)

student = {'이름': '가람', '성적': {'국어': 90}, '과목': ['국어', '수학']}
print(student['성적']['국어'])  # 90
print(student['과목'][1])       # 수학
print(student.get('나이', 0))   # 0

tasks = {'운동', '숙제', '운동'}
empty = set()
print(len(tasks))           # 2
print('운동' in tasks)      # True
print(set([1, 1, 2, 3]))   # 원소는 1, 2, 3

tasks = set()
tasks.add('운동')
tasks.add('숙제')
tasks.add('게임')
tasks.add('게임')
tasks.remove('숙제')
tasks.discard('쉬기')
print(len(tasks))       # 2
print(sorted(tasks))    # ['게임', '운동']
