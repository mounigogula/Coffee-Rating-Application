import sqlite3

# Connect (this creates coffee.db in your folder)
conn = sqlite3.connect('coffee.db')

# Create table
conn.execute('''
CREATE TABLE coffees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT,
    image_url TEXT,
    votes INTEGER DEFAULT 0
)
''')

# Insert sample coffees
coffees = [
    ('Ethiopian Yirgacheffe', 'Floral aroma, bright acidity, and smooth body.', '/static/images/yirgacheffe.jpg', 0),
    ('Sumatra Mandheling', 'Earthy, full-bodied, low acidity.', '/static/images/mandheling.jpg', 0),
    ('Cold Brew Nitro', 'Smooth, creamy texture with chocolate notes.', '/static/images/nitro.jpg', 0),
    ('Vanilla Latte', 'Sweet vanilla flavor with steamed milk.', '/static/images/vanilla_latte.jpg', 0),
    ('Mexican Chiapas', 'Nutty and balanced with mild acidity.', '/static/images/chiapas.jpg', 0),
    ('Espresso', 'Bold, rich, and concentrated coffee shot.', '/static/images/espresso.jpg', 0),
    ('Mocha', 'Chocolate-flavored coffee with milk foam.', '/static/images/mocha.jpg', 0)
]

conn.executemany('INSERT INTO coffees (name, description, image_url, votes) VALUES (?, ?, ?, ?)', coffees)
conn.commit()
conn.close()

print("✅ Database created successfully with sample coffees!")
