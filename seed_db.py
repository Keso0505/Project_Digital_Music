import mysql.connector
from faker import Faker
import random
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv('DB_HOST', '127.0.0.1'),
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', 'LtcsjrjB05'),
        database=os.getenv('DB_NAME', 'music_platform')
    )

def clear_tables():
    conn = get_db_connection()
    cursor = conn.cursor()

    # Disable foreign key checks to avoid constraint errors during deletion
    cursor.execute('SET FOREIGN_KEY_CHECKS = 0;')

    tables = ['ListeningLog', 'Reviews', 'Songs', 'Albums', 'Events', 'Artists', 'Users']

    for table in tables:
        cursor.execute(f'DELETE FROM {table}')
        cursor.execute(f'ALTER TABLE {table} AUTO_INCREMENT = 1')

    # Re-enable foreign key checks
    cursor.execute('SET FOREIGN_KEY_CHECKS = 1;')

    conn.commit()
    cursor.close()
    conn.close()
    print("All tables cleared successfully!")

def insert_sample_data():
    conn = get_db_connection()
    cursor = conn.cursor()
    fake = Faker()

    # Insert sample users
    user_ids = []
    for i in range(1, 6):
        name = fake.name()
        email = fake.email()
        username = fake.user_name()
        password = fake.password()
        registration_date = fake.date_time_this_year()
        user_type = random.choice(['artist', 'listener'])

        cursor.execute('''
            INSERT INTO Users (name, email, username, password, registration_date, user_type)
            VALUES (%s, %s, %s, %s, %s, %s)
        ''', (name, email, username, password, registration_date, user_type))
        user_ids.append(i)

    print("Inserted Users with IDs:", user_ids)

    # Fictional artist names and bios
    artist_names = ["Aurora Sky", "Eclipse Band", "Nova Solo", "Stellar Group", "Cosmic Beats"]
    artist_bios = [
        "Aurora Sky is a fictional singer-songwriter known for ethereal melodies and captivating lyrics.",
        "Eclipse Band is a fictional rock band that blends classic and modern rock influences.",
        "Nova Solo is a fictional pop artist known for catchy hooks and vibrant performances.",
        "Stellar Group is a fictional jazz ensemble that explores new dimensions in jazz music.",
        "Cosmic Beats is a fictional electronic music duo known for their innovative soundscapes."
    ]

    # Insert sample artists
    for i in range(1, 6):
        user_id = i
        artist_name = artist_names[i-1]
        bio = artist_bios[i-1]
        profile_picture = fake.image_url()

        print(f"Inserting Artist with user_id: {user_id}")
        cursor.execute('''
            INSERT INTO Artists (user_id, artist_name, bio, profile_picture)
            VALUES (%s, %s, %s, %s)
        ''', (user_id, artist_name, bio, profile_picture))

    # Fictional album titles
    album_titles = [
        "Midnight Horizons", "Echoes of Dawn", "Starlight Serenade", "Neon Dreams", "Ocean Waves",
    ]

    # Insert sample albums
    for i in range(1, 6):
        artist_id = i
        title = album_titles[i-1]
        release_date = fake.date_between(start_date='-5y', end_date='today')
        cover = fake.image_url()

        cursor.execute('''
            INSERT INTO Albums (artist_id, title, release_date, cover)
            VALUES (%s, %s, %s, %s)
        ''', (artist_id, title, release_date, cover))

    # Fictional song titles
    song_titles = [
        "Midnight Journey", "Sunrise Melody", "Starlight Waltz", "Neon Pulse", "Ocean Breeze",
        "Mystic River", "Golden Hour", "Twilight Serenade", "Moonlight Sonata", "Sunset Rhapsody",
        "Aurora Lights", "Echoes in the Dark", "Celestial Dance", "Dreamland", "Horizon Glow",
        "Cosmic Voyage", "Galactic Groove", "Interstellar Love", "Quantum Leap", "Nebula Nights"
    ]

    # Insert sample songs
    for i in range(1, 21):
        artist_id = random.randint(1, 5)
        album_id = random.randint(1, 5)
        title = song_titles[i-1]
        length = random.randint(120, 400)
        genre = random.choice(['Pop', 'Rock', 'Jazz', 'Hip-Hop', 'Classical', 'Electronic'])
        release_date = fake.date_between(start_date='-5y', end_date='today')
        listenings = random.randint(0, 1000)

        cursor.execute('''
            INSERT INTO Songs (title, length, genre, release_date, listenings, artist_id, album_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        ''', (title, length, genre, release_date, listenings, artist_id, album_id))

    # Fictional event titles and descriptions
    event_titles = [
        "Starlight Concert Tour", "Summer Music Festival", "Live Under the Stars", "Unplugged Evening", "Album Launch Party",
        "Charity Music Night", "Holiday Harmony", "Fan Appreciation Concert", "Music Awards Gala", "Collaborative Jam Night"
    ]

    event_descriptions = [
        "Join us for an unforgettable night of music and fun at the Starlight Concert Tour!",
        "Enjoy a summer evening filled with hits and new songs at the Summer Music Festival.",
        "Experience an intimate evening of live music under the stars at Live Under the Stars.",
        "A special unplugged session featuring acoustic versions of your favorite songs.",
        "Celebrate the release of the new album with a night of music and celebration at the Album Launch Party.",
        "A charity concert to support a good cause with all proceeds going to charity at Charity Music Night.",
        "A holiday special featuring festive songs and seasonal cheer at Holiday Harmony.",
        "A night dedicated to the fans, featuring requests and fan favorites at Fan Appreciation Concert.",
        "A glamorous night celebrating the best in music at the Music Awards Gala.",
        "An exciting night of collaborations with special guest artists at Collaborative Jam Night."
    ]

    # Insert sample events
    for i in range(1, 11):
        artist_id = random.randint(1, 5)
        title = event_titles[i-1]
        date = fake.future_datetime(end_date="+30d")
        place = fake.city()
        description = event_descriptions[i-1]

        cursor.execute('''
            INSERT INTO Events (artist_id, title, date, place, description)
            VALUES (%s, %s, %s, %s, %s)
        ''', (artist_id, title, date, place, description))

    # Insert sample reviews
    for i in range(1, 21):
        user_id = random.randint(1, 5)
        song_id = random.randint(1, 20)
        rating = random.randint(1, 5)
        comments = fake.text(max_nb_chars=200)
        date = fake.date_time_this_year()

        cursor.execute('''
            INSERT INTO Reviews (user_id, song_id, rating, comments, date)
            VALUES (%s, %s, %s, %s, %s)
        ''', (user_id, song_id, rating, comments, date))

    # Insert sample listening logs
    for i in range(1, 51):
        user_id = random.randint(1, 5)
        song_id = random.randint(1, 20)
        timestamp = fake.date_time_this_year()

        cursor.execute('''
            INSERT INTO ListeningLog (user_id, song_id, timestamp)
            VALUES (%s, %s, %s)
        ''', (user_id, song_id, timestamp))

    conn.commit()
    cursor.close()
    conn.close()
    print("Sample data inserted successfully!")

if __name__ == '__main__':
    clear_tables()
    insert_sample_data()
