import sqlite3
database = 'supplier2'
conn = sqlite3.connect(database)
print('opened data successfully')
import pandas as pd
tables = pd.read_sql(""" SELECT * FROM suppliers2;""",conn)
print (tables)
teams = pd.read_sql(""" SELECT * FROM suppliers2;""", conn)
print(teams)
matches = pd.read_sql(""" SELECT * FROM match WHERE match_winner == 7;""", conn)
MI_wins = pd.read_sql("""SELECT * FROM match where match_winner == 7:""", conn)
print(MI_wins)
MI_S8_S9 = pd.read_sql("""SELECT * FROM match WHERE match_winner == 7 and season_id IN (8,9);""", conn)
print(MI_S8_S9)
new_teams = pd.read_sql("""SELECT * FROM teams WHERE Team_Name LIKE 'De%';""", conn)
print(new_teams)
min_max_margin = pd.read_sql("""SELECT MIN (win_margin), MAX(win_margin) FROM match;""", conn)
print(min_max_margin)