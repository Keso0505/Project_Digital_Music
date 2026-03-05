from flask import Flask, render_template, request, redirect, url_for, flash, session
import mysql.connector
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

def get_db_connection():
    """Connect to MySQL database."""
    return mysql.connector.connect(
        host=os.getenv('DB_HOST', '127.0.0.1'),
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', 'LtcsjrjB05'),
        database=os.getenv('DB_NAME', 'music_platform')
    )

@app.route('/')
def index():
    """Display all songs on the homepage."""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM Songs')
    songs = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('index.html', songs=songs)

@app.route('/artist/<int:artist_id>')
def artist(artist_id):
    """Display artist profile and their songs."""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Fetch artist details
    cursor.execute('SELECT * FROM Artists WHERE artist_id = %s', (artist_id,))
    artist = cursor.fetchone()

    # Fetch songs by the artist
    cursor.execute('SELECT * FROM Songs WHERE artist_id = %s', (artist_id,))
    songs = cursor.fetchall()

    cursor.close()
    conn.close()
    return render_template('artist.html', artist=artist, songs=songs)

@app.route('/song/<int:song_id>')
def song(song_id):
    """Display song details and its reviews."""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Fetch song details
    cursor.execute('SELECT * FROM Songs WHERE song_id = %s', (song_id,))
    song = cursor.fetchone()

    # Fetch reviews for the song
    cursor.execute('SELECT Reviews.*, Users.name FROM Reviews JOIN Users ON Reviews.user_id = Users.user_id WHERE song_id = %s', (song_id,))
    reviews = cursor.fetchall()

    cursor.close()
    conn.close()
    return render_template('song.html', song=song, reviews=reviews)

@app.route('/albums')
def albums():
    """Display a list of all albums with artist names."""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Fetch albums with artist information
    cursor.execute('''
        SELECT Albums.*, Artists.artist_name
        FROM Albums
        JOIN Artists ON Albums.artist_id = Artists.artist_id
    ''')
    albums = cursor.fetchall()

    cursor.close()
    conn.close()
    return render_template('albums.html', albums=albums)

@app.route('/album/<int:album_id>')
def album(album_id):
    """Display album details and its songs."""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Fetch album details with artist name
    cursor.execute('''
        SELECT Albums.*, Artists.artist_name
        FROM Albums
        JOIN Artists ON Albums.artist_id = Artists.artist_id
        WHERE Albums.album_id = %s
    ''', (album_id,))
    album = cursor.fetchone()

    # Fetch songs in this album
    cursor.execute('''
        SELECT Songs.*
        FROM Songs
        WHERE Songs.album_id = %s
    ''', (album_id,))
    songs = cursor.fetchall()

    cursor.close()
    conn.close()
    return render_template('album.html', album=album, songs=songs)

@app.route('/events')
def events():
    """Display a list of all events."""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
        SELECT Events.*, Artists.artist_name
        FROM Events
        JOIN Artists ON Events.artist_id = Artists.artist_id
    ''')
    events = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('events.html', events=events)

@app.route('/listen/<int:song_id>', methods=['POST'])
def log_song_play(song_id):
    """Log that a user has listened to a song."""
    if 'user_id' not in session:
        flash('You need to log in to listen to songs.', 'error')
        return redirect(url_for('login'))

    user_id = session['user_id']
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.callproc('LogSongPlay', (song_id, user_id))
        conn.commit()
        flash('Song play logged successfully!', 'success')
    except Exception as e:
        conn.rollback()
        flash(f'An error occurred: {e}', 'error')
    finally:
        cursor.close()
        conn.close()
    return redirect(url_for('song', song_id=song_id))

@app.route('/song/<int:song_id>/review', methods=['POST'])
def add_review(song_id):
    """Add a review to a song."""
    if 'user_id' not in session:
        flash('You need to log in to add a review.', 'error')
        return redirect(url_for('login'))

    user_id = session['user_id']
    rating = request.form['rating']
    comments = request.form['comments']

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO Reviews (user_id, song_id, rating, comments) VALUES (%s, %s, %s, %s)',
        (user_id, song_id, rating, comments)
    )
    conn.commit()
    cursor.close()
    conn.close()

    flash('Review added successfully!', 'success')
    return redirect(url_for('song', song_id=song_id))

@app.route('/song/<int:song_id>/review_count')
def get_review_count(song_id):
    """Get the review count for a song."""
    conn = get_db_connection()
    cursor = conn.cursor()

    result = cursor.callfunc('GetReviewCount', [song_id])
    review_count = result

    cursor.close()
    conn.close()

    return f"Review count for song {song_id}: {review_count}"

@app.route('/artists')
def artists():
    """Display a list of all artists."""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM Artists')
    artists = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('artists.html', artists=artists)

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Handle user login."""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM Users WHERE username = %s AND password = %s', (username, password))
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if user:
            session['user_id'] = user['user_id']
            session['username'] = user['username']
            flash('You have been logged in!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Login unsuccessful. Please check your username and password.', 'error')

    return render_template('login.html')

@app.route('/logout')
def logout():
    """Handle user logout."""
    session.pop('user_id', None)
    session.pop('username', None)
    flash('You have been logged out!', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
