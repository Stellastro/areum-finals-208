import pandas as pd

df = pd.DataFrame({
    '학생번호': range(1, 13),
    '공부시간': [1, 2, None, 4, 5, 6, 7, 8, 9, 10, 11, 120],
    '출석률': [60, 65, 70, 75, None, 85, 88, 90, 92, 95, 97, 99],
    '점수': [40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95]
})
print(df)

print(df.isna())            # 결측치이면 True
print(df.isna().sum())      # 열별 결측치 수: 학생번호 0, 공부시간 1, 출석률 1, 점수 0
print(df.isna().sum(axis=1)) # 학생별 결측치 수

rows_removed = df.dropna(axis=0)       # 결측치가 있는 행 삭제
columns_removed = df.dropna(axis=1)    # 결측치가 있는 열 삭제
print(rows_removed.shape)             # (10, 4)
print(columns_removed.shape)          # (12, 2)

score_known = df.dropna(subset=['점수']) # 목표 점수가 있는 행만 선택

from sklearn.model_selection import train_test_split

X = df[['공부시간', '출석률']]   # 입력 특성: 2차원 표
y = df['점수']                 # 예측할 목표: 1차원
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)
print(X_train.shape, X_test.shape)    # (9, 2), (3, 2)

mean_train = X_train.copy()
mean_test = X_test.copy()
for column in X_train.columns:
    average = X_train[column].mean()
    mean_train[column] = mean_train[column].fillna(average)
    mean_test[column] = mean_test[column].fillna(average)

print(X_train['공부시간'].mean())  # 20.125
print(mean_train.isna().sum())     # 두 열 모두 0

X_train_filled = X_train.copy()
X_test_filled = X_test.copy()
for column in X_train.columns:
    middle = X_train[column].median()
    X_train_filled[column] = X_train_filled[column].fillna(middle)
    X_test_filled[column] = X_test_filled[column].fillna(middle)

print(X_train['공부시간'].median())  # 6.5
print(X_train['출석률'].median())    # 86.5
print(X_train_filled.isna().sum())    # 두 열 모두 0

Q1 = X_train_filled['공부시간'].quantile(0.25)
Q3 = X_train_filled['공부시간'].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR
print(Q1, Q3, lower, upper)  # 5.0, 8.0, 0.5, 12.5

X_train_fixed = X_train_filled.copy()
X_test_fixed = X_test_filled.copy()
X_train_fixed.loc[X_train_fixed['공부시간'] > upper, '공부시간'] = upper
X_train_fixed.loc[X_train_fixed['공부시간'] < lower, '공부시간'] = lower
X_test_fixed.loc[X_test_fixed['공부시간'] > upper, '공부시간'] = upper
X_test_fixed.loc[X_test_fixed['공부시간'] < lower, '공부시간'] = lower

from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()
X_train_scaled = pd.DataFrame(
    scaler.fit_transform(X_train_fixed), columns=X_train.columns, index=X_train.index
)
X_test_scaled = pd.DataFrame(
    scaler.transform(X_test_fixed), columns=X_test.columns, index=X_test.index
)
print(X_train_scaled.min())  # 각 열 0
print(X_train_scaled.max())  # 각 열 1

import matplotlib.pyplot as plt

plt.rcParams['font.family'] = 'Malgun Gothic'  # Windows 한글 글꼴
plt.rcParams['axes.unicode_minus'] = False
plot_df = X_train_fixed.copy()
plot_df['점수'] = y_train  # 같은 index의 학생끼리 연결

from seaborn import heatmap

plt.figure(figsize=(6, 5))
heatmap(plot_df.corr(), annot=True, fmt='.2f', cmap='Greys', vmin=-1, vmax=1)
plt.title('훈련 자료의 상관계수')
plt.tight_layout()
plt.show()

plt.figure(figsize=(6, 4))
plt.scatter(plot_df['공부시간'], plot_df['점수'], color='black')
plt.xlabel('공부시간')
plt.ylabel('점수')
plt.title('공부시간과 점수')
plt.tight_layout()
plt.show()

counts = [(y_train < 70).sum(), (y_train >= 70).sum()]
plt.figure(figsize=(6, 4))
plt.bar(['70점 미만', '70점 이상'], counts, color='gray')
plt.xlabel('점수 구간')
plt.ylabel('학생 수')
plt.title('훈련 자료의 구간별 학생 수')
plt.tight_layout()
plt.show()
