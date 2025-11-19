import spotipy
from spotipy.oauth2 import SpotifyOAuth

# Spotify app credentials, replace with your own
client_id = "YOUR_CLIENT_ID"
client_secret = "YOUR_CLIENT_SECRET"
redirect_uri = "YOUR_REDIRECT_URI"

scope = "playlist-read-private playlist-read-collaborative user-library-modify"

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=client_id,
                                               client_secret=client_secret,
                                               redirect_uri=redirect_uri,
                                               scope=scope))

# Get current user's playlists
playlists = sp.current_user_playlists()
track_ids = []

# Iterate through each playlist you own
while playlists:
    for playlist in playlists['items']:
        # Only personal playlists created by the user
        if playlist['owner']['id'] == sp.me()['id']:
            print(f"Processing playlist: {playlist['name']}")
            tracks = sp.playlist_tracks(playlist['id'])
            # Collect track IDs
            while tracks:
                track_ids.extend([
                    item['track']['id']
                    for item in tracks['items'] if item['track'] and item['track']['id']
                ])
                if tracks['next']:
                    tracks = sp.next(tracks)
                else:
                    tracks = None
    if playlists['next']:
        playlists = sp.next(playlists)
    else:
        playlists = None

# Spotify API: can only save up to 50 tracks at a time
for i in range(0, len(track_ids), 50):
    sp.current_user_saved_tracks_add(track_ids[i:i+50])
    print(f"Added tracks {i}-{i+50}")

print("All playlist songs added to liked songs!")
