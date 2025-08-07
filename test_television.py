import pytest
from television import Television

def test_init():
    """Test initial TV values using __str__"""
    tv = Television()
    assert str(tv) == "Power=False, Channel=0, Volume=0"

def test_power_on():
    """Test TV details when powered on"""
    tv = Television()
    tv.power()
    assert str(tv) == "Power=True, Channel=0, Volume=0"

def test_power_off():
    """Test TV details when powered off"""
    tv = Television()
    tv.power()  # turn on
    tv.power()  # turn off
    assert str(tv) == "Power=False, Channel=0, Volume=0"

def test_mute_on():
    """Test TV when on, volume increased once, then muted"""
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.mute()
    assert str(tv) == "Power=True, Channel=0, Volume=1"

def test_mute_off():
    """Test TV when on and unmuted"""
    tv = Television()
    tv.power()
    tv.mute()  # mute
    tv.mute()  # unmute
    assert str(tv) == "Power=True, Channel=0, Volume=0"

def test_mute_while_off():
    """Test TV when off and muted"""
    tv = Television()
    tv.mute()
    assert str(tv) == "Power=False, Channel=0, Volume=0"

def test_channel_up_off():
    """Test channel up when TV is off"""
    tv = Television()
    tv.channel_up()
    assert str(tv) == "Power=False, Channel=0, Volume=0"

def test_channel_up_on():
    """Test channel up when TV is on"""
    tv = Television()
    tv.power()
    tv.channel_up()
    assert str(tv) == "Power=True, Channel=1, Volume=0"

def test_channel_up_wrap():
    """Test channel up past max channel"""
    tv = Television()
    tv.power()
    for _ in range(Television.MAX_CHANNEL + 1):
        tv.channel_up()
    assert str(tv) == "Power=True, Channel=0, Volume=0"

def test_channel_down_off():
    """Test channel down when TV is off"""
    tv = Television()
    tv.channel_down()
    assert str(tv) == "Power=False, Channel=0, Volume=0"

def test_channel_down_wrap():
    """Test channel down past min channel"""
    tv = Television()
    tv.power()
    tv.channel_down()
    assert str(tv) == "Power=True, Channel=3, Volume=0"

def test_volume_up_off():
    """Test volume up when TV is off"""
    tv = Television()
    tv.volume_up()
    assert str(tv) == "Power=False, Channel=0, Volume=0"

def test_volume_up_on():
    """Test volume up when TV is on"""
    tv = Television()
    tv.power()
    tv.volume_up()
    assert str(tv) == "Power=True, Channel=0, Volume=1"

def test_volume_up_muted():
    """Test volume up when muted"""
    tv = Television()
    tv.power()
    tv.mute()
    tv.volume_up()
    assert str(tv) == "Power=True, Channel=0, Volume=1"

def test_volume_up_max():
    """Test volume up at max volume"""
    tv = Television()
    tv.power()
    for _ in range(Television.MAX_VOLUME + 1):
        tv.volume_up()
    assert str(tv) == "Power=True, Channel=0, Volume=2"

def test_volume_down_off():
    """Test volume down when TV is off"""
    tv = Television()
    tv.volume_down()
    assert str(tv) == "Power=False, Channel=0, Volume=0"

def test_volume_down_on():
    """Test volume down after increasing volume"""
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.volume_up()  # volume at 2
    tv.volume_down()
    assert str(tv) == "Power=True, Channel=0, Volume=1"

def test_volume_down_muted():
    """Test volume down when muted"""
    tv = Television()
    tv.power()
    tv.volume_up()  # volume at 1
    tv.mute()
    tv.volume_down()
    assert str(tv) == "Power=True, Channel=0, Volume=0"

def test_volume_down_min():
    """Test volume down at min volume"""
    tv = Television()
    tv.power()
    tv.volume_down()
    tv.volume_down()
    assert str(tv) == "Power=True, Channel=0, Volume=0"