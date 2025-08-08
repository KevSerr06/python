class Television:

    MIN_VOLUME: int = 0
    MAX_VOLUME: int = 2
    MIN_CHANNEL: int = 0
    MAX_CHANNEL: int = 3

    def __init__(self) -> None:
        """Starts Television with default values"""
        self.__status: bool = False
        self.__muted: bool = False
        self.__volume: int = self.MIN_VOLUME
        self.__channel: int = self.MIN_CHANNEL

    def power(self) -> None:
        """Toggles the power of the television"""
        self.__status = not self.__status

    def mute(self) -> None:
        """Toggles the mute of the television if on"""
        if self.__muted:
            self.__muted = not self.__muted

    def channel_up(self) -> None:
        """Toggles the channel up if on"""
        if self.__status:
            if self.__channel == self.MAX_CHANNEL:
                self.__channel = self.MIN_CHANNEL
            else:
                self.__channel += 1
    def channel_down(self) -> None:
        """Toggles the channel down if on"""
        if self.__status:
            if self.__channel == self.MIN_CHANNEL:
                self.__channel = self.MAX_CHANNEL
            else:
                self.__channel -= 1

    def volume_up(self) -> None:
        """Toggles the volume up if on and unmutes if muted."""
        if self.__status:
            if self.__muted:
                self.__muted = False
            if self.__volume < self.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        """Toggles the volume down if on and unmutes if muted."""
        if self.__status:
            if self.__muted:
                self.__muted = False
            if self.__volume > self.MIN_VOLUME:
                self.__volume -= 1

    def __str__(self) -> str:
        """Returns the status of the television"""
        return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}'