import yfinance as yf
import matplotlib.pyplot as plt

# 1. 코스피 데이터 가져오기 (2025년 5월 1일 ~ 7월 31일)
# 이제 2025년은 과거니까 데이터가 아주 잘 나올 거예요!
print("2025년 코스피 데이터를 가져오는 중입니다...")
data = yf.download('^KS11', start='2025-05-01', end='2025-07-31')

# 2. 엑셀(Numbers)용 파일 만들기
data.to_csv('kospi_2025.csv')
print("파일 저장 완료: kospi_2025.csv")

# 3. 점선 그래프 그리기
plt.figure(figsize=(12, 6))
# linestyle='--'가 점선을 만들고, marker='o'가 점을 찍어줘요.
plt.plot(data['Close'], color='red', linestyle='--', marker='o', label='KOSPI')
plt.title('2025 KOSPI Index (May - July)')
plt.xlabel('Date')
plt.ylabel('Index Value')
plt.legend()
plt.grid(True)
plt.show()