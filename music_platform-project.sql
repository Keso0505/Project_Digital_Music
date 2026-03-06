CREATE DATABASE music_platform;
USE music_platform;

CREATE TABLE Users(
	user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(100) NOT NULL,
    registration_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    user_type ENUM('artist','listener') NOT NULL
); 

CREATE TABLE Artists(
	artist_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    artist_name VARCHAR(100) NOT NULL,
    bio TEXT,
    profile_picture VARCHAR(255),
    FOREIGN KEY (user_id) REFERENCES Users(user_id) ON DELETE CASCADE
);


CREATE TABLE Songs(
	song_id INT AUTO_INCREMENT PRIMARY KEY,
    artist_id INT NOT NULL,
    title VARCHAR(100) NOT NULL,
    length INT NOT NULL,
    genre VARCHAR(50),
    release_date DATE,
    listenings INT DEFAULT 0,
    FOREIGN KEY (artist_id) REFERENCES Artists(artist_id) ON DELETE CASCADE
);

CREATE TABLE Albums(
	album_id INT AUTO_INCREMENT PRIMARY KEY,
    artist_id INT NOT NULL,
    title VARCHAR(100) NOT NULL,
    release_date DATE,
    cover VARCHAR(255),
    FOREIGN KEY (artist_id) REFERENCES Artists(artist_id) ON DELETE CASCADE
);

CREATE TABLE Reviews(
	review_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    song_id INT NOT NULL,
    rating INT CHECK (rating BETWEEN 1 AND 5),
    comments VARCHAR(255),
    date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES Users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (song_id) REFERENCES Songs(song_id) ON DELETE CASCADE
);

CREATE TABLE Events(
	event_id INT AUTO_INCREMENT PRIMARY KEY,
    artist_id INT NOT NULL,
    title VARCHAR(100) NOT NULL,
    date DATETIME NOT NULL,
    place VARCHAR(100) NOT NULL,
    description VARCHAR(255),
    FOREIGN KEY (artist_id) REFERENCES Artists(artist_id) ON DELETE CASCADE
);

CREATE TABLE ListeningLog (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    song_id INT NOT NULL,
    user_id INT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (song_id) REFERENCES Songs(song_id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES Users(user_id) ON DELETE CASCADE
);


SELECT Songs.title, Songs.length, Artists.artist_name
FROM Songs
JOIN Artists ON Songs.artist_id=Artists.artist_id;

SELECT Artists.artist_name, SUM(Songs.listenings) AS total_listenings
FROM Artists
JOIN Songs ON Artists.artist_id=Songs.artist_id
GROUP BY Artists.artist_id
ORDER BY total_listenings DESC
LIMIT 3;

DELIMITER //
CREATE FUNCTION GetReviewCount(song_id_param INT)
RETURNS INT
DETERMINISTIC
BEGIN
    DECLARE review_count INT;
    SELECT COUNT(*) INTO review_count
    FROM Reviews
    WHERE song_id = song_id_param;
    RETURN review_count;
END //
DELIMITER ;

DELIMITER //

CREATE PROCEDURE LogSongPlay(IN song_id_param INT, IN user_id_param INT)
BEGIN
    -- Uppdatera lyssningar
    UPDATE Songs
    SET listenings = listenings + 1
    WHERE song_id = song_id_param;

    -- Logga aktiviteten
    INSERT INTO ListeningLog (song_id, user_id, timestamp)
    VALUES (song_id_param, user_id_param, NOW());
END //

DELIMITER ;

DELIMITER //
CREATE TRIGGER UpdateAverageRating
AFTER INSERT ON Reviews
FOR EACH ROW
BEGIN
    UPDATE Songs
    SET average_rating = (
        SELECT AVG(rating)
        FROM Reviews
        WHERE song_id = NEW.song_id
    )
    WHERE song_id = NEW.song_id;
END //
DELIMITER ;


ALTER TABLE Songs ADD COLUMN album_id INT;
ALTER TABLE Songs ADD COLUMN average_rating DECIMAL(3, 2) DEFAULT 0;




