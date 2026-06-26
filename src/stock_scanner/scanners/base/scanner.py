from abc import ABC, abstractmethod


class Scanner(ABC):

    @abstractmethod
    async def process(self, event):
        pass