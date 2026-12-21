import pygame
import elemnts.settings as settings

music_folder = settings.base_path / "music"
volume = 0.2

def load_music(music_file):
    sound = pygame.mixer.Sound(music_folder / music_file)
    sound.set_volume(volume)
    return sound

sounds = {
    "background" : load_music("music.ogg"),
    "coin" : load_music("coin.wav"),
    "jump" : load_music("jump.wav"),
    "key" : load_music("key.wav"),
    "hurt" : load_music("hurt.wav"),
    "bomb_pickup" : load_music("bomb_pickup.wav"),
    "bomb_thrown" : load_music("bomb_throw.wav"),
    "explosion" : load_music("explosion.wav"),
    "next_level" : load_music("next_level.wav"),
    "medkit" : load_music("medkit.wav")
}

def play_sound(sound_name):
    if sound_name in sounds:
        sounds[sound_name].play()