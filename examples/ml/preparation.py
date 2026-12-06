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

from sklearn.impute import SimpleImputer

mean_imputer = SimpleImputer(strategy='mean')
mean_train = mean_imputer.fit_transform(X_train)
mean_test = mean_imputer.transform(X_test)
print(mean_imputer.statistics_)  # 훈련 열별 평균: [20.125, 83.0]

from sklearn.impute import SimpleImputer

imputer = SimpleImputer(strategy='median')
X_train_filled = pd.DataFrame(
    imputer.fit_transform(X_train), columns=X_train.columns, index=X_train.index
)
X_test_filled = pd.DataFrame(
    imputer.transform(X_test), columns=X_test.columns, index=X_test.index
)
print(imputer.statistics_)       # [6.5, 86.5]
print(X_train_filled.isna().sum()) # 각 열의 결측치 수 0

q1 = X_train_filled.quantile(0.25)
q3 = X_train_filled.quantile(0.75)
iqr = q3 - q1
lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

X_train_fixed = X_train_filled.clip(lower=lower, upper=upper, axis=1)
X_test_fixed = X_test_filled.clip(lower=lower, upper=upper, axis=1)
print(lower)
print(upper)
# 공부시간: Q1=5, Q3=8, IQR=3, 경계 [0.5, 12.5]
# 훈련 자료의 공부시간 120은 상한 12.5로 보정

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

from sklearn.feature_selection import SelectKBest, f_regression

selector = SelectKBest(score_func=f_regression, k=1)
X_train_selected = selector.fit_transform(X_train_scaled, y_train)
X_test_selected = selector.transform(X_test_scaled)
selected_columns = X_train_scaled.columns[selector.get_support()]
print(selected_columns.tolist())  # ['출석률']
print(X_train_selected.shape, X_test_selected.shape)  # (9, 1), (3, 1)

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
