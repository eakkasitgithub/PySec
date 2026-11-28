from pysec.fundamentals import classify_severity

for score in (0, 2.5, 5.0, 8.0, 9.5):
    print(score, classify_severity(score))

try:
    classify_severity(12)
except ValueError as error:
    print(f"Rejected invalid input: {error}")
