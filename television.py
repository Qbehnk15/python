class Television:
    """
    A class for a TV that can turn on/off, change channels, adjust volume, and mute.
    Has min and max for volume and channels.
    """

    # These are the class constants for min/max stuff
    MIN_VOLUME: int = 0
    MAX_VOLUME: int = 2
    MIN_CHANNEL: int = 0
    MAX_CHANNEL: int = 3

    def __init__(self) -> None:
        """Makes a new TV that's off, not muted, at min volume and channel"""
        self.__status: bool = False  # starts off
        self.__muted: bool = False   # starts not muted
        self.__volume: int = self.MIN_VOLUME  # starts at 0
        self.__channel: int = self.MIN_CHANNEL  # starts at 0

    def power(self) -> None:
        """Turns TV on if off, off if on"""
        self.__status = not self.__status

    def mute(self) -> None:
        """Mutes if not muted, unmutes if muted - but only if TV is on"""
        if self.__status:  # only works if TV is on
            self.__muted = not self.__muted

    def channel_up(self) -> None:
        """Goes up one channel, wraps around to min at max"""
        if self.__status:  # only if on
            if self.__channel == self.MAX_CHANNEL:
                self.__channel = self.MIN_CHANNEL  # wrap around
            else:
                self.__channel += 1  # normal increase

    def channel_down(self) -> None:
        """Goes down one channel, wraps around to max at min"""
        if self.__status:  # only if on
            if self.__channel == self.MIN_CHANNEL:
                self.__channel = self.MAX_CHANNEL  # wrap around
            else:
                self.__channel -= 1  # normal decrease

    def volume_up(self) -> None:
        """Turns volume up one, unmutes if muted, stops at max"""
        if self.__status:  # only if on
            if self.__muted:  # unmute first if muted
                self.__muted = False
            if self.__volume < self.MAX_VOLUME:  # don't go past max
                self.__volume += 1

    def volume_down(self) -> None:
        """Turns volume down one, unmutes if muted, stops at min"""
        if self.__status:  # only if on
            if self.__muted:  # unmute first if muted
                self.__muted = False
            if self.__volume > self.MIN_VOLUME:  # don't go below min
                self.__volume -= 1

    def __str__(self) -> str:
        """Shows TV status like: Power=True, Channel=2, Volume=1"""
        power_status = 'True' if self.__status else 'False'
        return f"Power={power_status}, Channel={self.__channel}, Volume={self.__volume}"
