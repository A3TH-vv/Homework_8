class PlaylistService:
    """Сервіс для роботи з опцією 'Ідеальний Плейлист'."""

    def __init__(self):
        # Ключ — настрій або жанр, значення — посилання на готовий плейлист
        self.playlists = {
            "Chill/Relax": "https://open.spotify.com/playlist/37i9dQZF1DX4WYpdgoIcn6",
            "Energy/Party": "https://open.spotify.com/playlist/37i9dQZF1DXaXB8fQg7xif",
            "Road Trip Classics": "https://open.spotify.com/playlist/37i9dQZF1DWWMOmoXKqHTD",
            "Hip-Hop": "https://open.spotify.com/playlist/37i9dQZF1DX0XUsuxWHRQd",
            "Lo-Fi": "https://open.spotify.com/playlist/37i9dQZF1DWWQRwui0ExPn",
            "Pop Hits": "https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M",
        }

    def get_available_options(self):
        return list(self.playlists.keys())

    def get_playlist_link(self, option_name):
        return self.playlists.get(option_name)
