import mysql.connector
from faker import Faker
import random
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

fake = Faker()

def get_db_connection():
    """Connect to MySQL database."""
    return mysql.connector.connect(
        host=os.getenv('DB_HOST', '127.0.0.1'),
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', 'LtcsjrjB05'),
        database=os.getenv('DB_NAME', 'music_platform')
    )

def clear_tables():
    """Clear all data from the tables."""
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('SET FOREIGN_KEY_CHECKS = 0;')

    cursor.execute('TRUNCATE TABLE ListeningLog;')
    cursor.execute('TRUNCATE TABLE Reviews;')
    cursor.execute('TRUNCATE TABLE Events;')
    cursor.execute('TRUNCATE TABLE Songs;')
    cursor.execute('TRUNCATE TABLE Albums;')
    cursor.execute('TRUNCATE TABLE Artists;')
    cursor.execute('TRUNCATE TABLE Users;')

    cursor.execute('SET FOREIGN_KEY_CHECKS = 1;')

    conn.commit()
    cursor.close()
    conn.close()
    print("All tables cleared successfully!")

def generate_unique_artist_name(index):
    """Generate a unique artist name using a combination of first and last names."""
    first_names = [
        "Luna", "Orion", "Nova", "Phoenix", "Aurora", "Cosmo", "Stella", "Zenith", "Nebula", "Comet",
        "Astra", "Celeste", "Sirius", "Lyra", "Andromeda", "Polaris", "Vega", "Cassiopeia", "Draco", "Pegasus",
        "Jasper", "Leo", "Aries", "Taurus", "Gemini", "Cancer", "Virgo", "Libra", "Scorpio", "Sagittarius",
        "River", "Sky", "Forest", "Meadow", "Storm", "Frost", "Blaze", "Ash", "Dusk", "Dawn"
    ]

    last_names = [
        "Star", "Sky", "Moon", "Sun", "River", "Stone", "Wolf", "Fox", "Hawk", "Bear",
        "Storm", "Frost", "Blaze", "Ash", "Dusk", "Dawn", "Hill", "Brook", "Pine", "Oak",
        "Smith", "Johnson", "Williams", "Brown", "Jones", "Miller", "Davis", "Garcia", "Rodriguez", "Wilson",
        "Taylor", "Anderson", "Thomas", "Jackson", "White", "Harris", "Martin", "Thompson", "Moore", "Clark"
    ]

    # Use index to ensure uniqueness
    first_name = first_names[index % len(first_names)]
    last_name = last_names[random.randint(0, len(last_names)-1)]  # Random last name for variety
    return f"{first_name} {last_name}"

def generate_cover_image_url(artist_name, album_title):
    """Generate a placeholder cover image URL."""
    width = random.choice([300, 400, 500, 600])
    height = random.choice([300, 400, 500, 600])
    return f"https://picsum.photos/{width}/{height}?random={random.randint(1, 10000)}"

def generate_profile_image_url(artist_name):
    """Generate a placeholder profile image URL."""
    size = random.choice([150, 200, 250])
    return f"https://picsum.photos/{size}?random={random.randint(1, 10000)}"

def insert_sample_data():
    """Insert sample data into the database."""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # List of realistic song titles
    song_titles = [
        "Summer Nights", "Heartbeat", "Midnight Sky", "Lost in You", "Echoes of Love",
        "City Lights", "Endless Dream", "Golden Hour", "Silent Whispers", "Ocean Breeze",
        "Starlight", "Fading Shadows", "New Dawn", "Broken Chains", "Wild Hearts",
        "Forever Young", "Dancing in the Rain", "Sweet Melody", "Unspoken Words", "Horizon",
        "Sunset Serenade", "Moonlight Sonata", "Autumn Leaves", "Winter's Tale", "Spring Awakening",
        "Starry Night", "Endless Love", "Sweet Escape", "Beautiful Day", "Dreamcatcher",
        "Morning Glory", "Silent Night", "Eternal Flame", "Heaven's Door", "Sweet Child O' Mine",
        "Bohemian Rhapsody", "Imagine", "Yesterday", "Hotel California", "Smells Like Teen Spirit"
    ]

    # List of realistic album titles
    album_titles = [
        "Greatest Hits", "The Collection", "Live Sessions", "Acoustic", "Remixes",
        "Unplugged", "The Beginning", "Revival", "Evolution", "Legacy",
        "Best Of", "Classic Tracks", "New Era", "Timeless", "Essentials"
    ]

    # List of realistic artist bios
    artist_bios = [
        "A multi-talented artist known for their unique blend of pop and rock music.",
        "An award-winning musician with a career spanning over two decades.",
        "A rising star in the music industry, known for their powerful vocals and emotional lyrics.",
        "A versatile artist who has experimented with various genres, from jazz to electronic.",
        "A legendary performer with numerous hit singles and albums.",
        "An innovative musician pushing the boundaries of modern music.",
        "A charismatic artist with a loyal fanbase and a string of successful tours.",
        "A prolific songwriter known for their introspective and poetic lyrics.",
        "A groundbreaking artist who has influenced a generation of musicians.",
        "A dynamic performer with a reputation for electrifying live shows.",
        "Known for their soulful voice and heartfelt lyrics that resonate with audiences worldwide.",
        "A visionary artist blending traditional sounds with modern electronic beats.",
        "A classically trained musician bringing a fresh perspective to contemporary music.",
        "An artist whose music transcends genres, creating a unique and captivating sound.",
        "With a voice that can move mountains, this artist has captured hearts around the globe."
    ]

    # List of realistic review comments
    review_comments = [
        "This song is absolutely amazing! The lyrics really speak to me.",
        "I love the melody and the production on this track. Well done!",
        "This is one of my favorite songs of the year. Can't stop listening to it!",
        "The vocals are incredible. Truly a masterpiece.",
        "This track has such a great vibe. Perfect for any mood.",
        "I've been a fan for years, and this song is another hit!",
        "The instrumentation is top-notch. Really impressive work.",
        "This song gives me chills every time I listen to it.",
        "I love how this song builds up. The climax is just perfect.",
        "This track is a great addition to their discography. Well done!",
        "The emotional depth in this song is incredible. It really touches my soul.",
        "This is the kind of music that makes life better. Thank you for creating it!",
        "I can't get enough of this song. It's been on repeat all week!",
        "The lyrics are so meaningful and the melody is catchy. Perfect combination!",
        "This artist never disappoints. Another fantastic track!"
    ]

    # Insert Users - Increased to 20 users to get more artists
    users = []
    for i in range(20):  # Increased from 15 to 20
        name = fake.name()
        email = fake.email()
        username = f"user_{fake.unique.random_int()}"  # Use unique username
        password = fake.password()
        user_type = random.choice(['artist', 'listener'])
        cursor.execute(
            'INSERT INTO Users (name, email, username, password, user_type) VALUES (%s, %s, %s, %s, %s)',
            (name, email, username, password, user_type)
        )
        user_id = cursor.lastrowid
        users.append((user_id, name, user_type))

    # Insert Artists
    artists = []
    for i, (user_id, name, user_type) in enumerate(users):
        if user_type == 'artist':
            artist_name = generate_unique_artist_name(i)  # Use unique artist name with varied surnames
            bio = random.choice(artist_bios)  # Use realistic bios
            profile_picture = generate_profile_image_url(artist_name)  # Use placeholder image URL
            cursor.execute(
                'INSERT INTO Artists (user_id, artist_name, bio, profile_picture) VALUES (%s, %s, %s, %s)',
                (user_id, artist_name, bio, profile_picture)
            )
            artist_id = cursor.lastrowid
            artists.append((artist_id, artist_name))

    # Insert Albums
    albums = []
    for artist_id, artist_name in artists:
        for _ in range(random.randint(1, 3)):
            title = f"{random.choice(album_titles)} by {artist_name}"
            release_date = fake.date_between(start_date='-5y', end_date='today')
            cover = generate_cover_image_url(artist_name, title)  # Use placeholder image URL
            cursor.execute(
                'INSERT INTO Albums (artist_id, title, release_date, cover) VALUES (%s, %s, %s, %s)',
                (artist_id, title, release_date, cover)
            )
            album_id = cursor.lastrowid
            albums.append((album_id, title, artist_id))

    # Insert Songs
    songs = []
    for artist_id, artist_name in artists:
        for _ in range(random.randint(5, 10)):
            title = random.choice(song_titles)
            length = random.randint(120, 400)
            genre = random.choice(['Pop', 'Rock', 'Jazz', 'Hip-Hop', 'Classical', 'Blues', 'Country', 'Electronic', 'R&B', 'Folk'])
            release_date = fake.date_between(start_date='-5y', end_date='today')
            listenings = random.randint(0, 10000)
            cursor.execute(
                'INSERT INTO Songs (artist_id, title, length, genre, release_date, listenings) VALUES (%s, %s, %s, %s, %s, %s)',
                (artist_id, title, length, genre, release_date, listenings)
            )
            song_id = cursor.lastrowid
            songs.append((song_id, title, artist_id))

    # Insert Reviews
    for user_id, name, user_type in users:
        if user_type == 'listener':
            for song_id, title, artist_id in songs:
                if random.random() < 0.3:  # 30% chance to review a song
                    rating = random.randint(1, 5)
                    comments = random.choice(review_comments)  # Use realistic comments
                    date = fake.date_time_between(start_date='-1y', end_date='now')
                    cursor.execute(
                        'INSERT INTO Reviews (user_id, song_id, rating, comments, date) VALUES (%s, %s, %s, %s, %s)',
                        (user_id, song_id, rating, comments, date)
                    )

    # Insert Events
    for artist_id, artist_name in artists:
        for _ in range(random.randint(1, 3)):
            event_types = ['Concert', 'Tour', 'Live Show', 'Performance', 'Festival']
            title = f"{artist_name}'s {random.choice(event_types)}"
            date = fake.future_datetime(end_date='+1y')
            place = fake.city()
            description = f"Join {artist_name} for an unforgettable night of music and entertainment."
            cursor.execute(
                'INSERT INTO Events (artist_id, title, date, place, description) VALUES (%s, %s, %s, %s, %s)',
                (artist_id, title, date, place, description)
            )

    conn.commit()
    cursor.close()
    conn.close()
    print(f"Sample data inserted successfully! {len(artists)} artists created.")

if __name__ == '__main__':
    clear_tables()  # Clear existing data
    insert_sample_data()  # Insert new sample data
