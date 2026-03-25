import sqlite3
import pandas as pd

# Connect database (creates file automatically)
conn = sqlite3.connect("demo.sqlite")

# Create table
conn.execute("""
CREATE TABLE IF NOT EXISTS MATCH (
             ID INTEGER PRIMARY KEY,
             TEAM TEXT,
             WIN_MARGIN INTEGER,
             SEASON_ID INTEGER
)
""")

conn.execute("INSERT INTO MATCH (TEAM, WIN_MARGIN, SEASON_ID) VALUES ('A', 10, 9)")
conn.execute("INSERT INTO MATCH (TEAM, WIN_MARGIN, SEASON_ID) VALUES ('B', 20, 9)")
conn.execute("INSERT INTO MATCH (TEAM, WIN_MARGIN, SEASON_ID) VALUES ('C', 15, 8)")
conn.execute("INSERT INTO MATCH (TEAM, WIN_MARGIN, SEASON_ID) VALUES ('D', 25, 9)")

conn.commit()

# Read data
df = pd.read_sql("SELECT * FROM MATCH", conn)
print(df)

# Average win margin per team (Season 9)
result1 = pd.read_sql("""
                      SELECT TEAM, AVG(WIN_MARGIN)
                      FROM MATCH
                      WHERE SEASON_ID = 9
                      GROUP BY TEAM
                      """, conn)
print(result1)

# Total win margin (Season 9)
result2 = pd.read_sql("""
                      SELECT SUM(WIN_MARGIN)
                      FROM MATCH
                      WHERE SEASON_ID = 9
                      """, conn)
print(result2)

# Min, Max, Avg win margin
result3 = pd.read_sql("""
                      SELECT MIN(WIN_MARGIN), MAX(WIN_MARGIN), AVG(WIN_MARGIN)
                      FROM MATCH
                      """, conn)
print(result3)
