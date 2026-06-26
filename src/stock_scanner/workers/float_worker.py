class FloatWorker:

    def __init__(
        self,
        loader
    ):

        self.loader = loader

    async def run(self):

        print(
            "Loading float database..."
        )

        await self.loader.load_all()

        print(
            "Float database loaded."
        )