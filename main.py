
from highrise import BaseBot

class Bot(BaseBot):

    def __init__(self):
        self.queue = []

    async def on_chat(self, user, message):
        message = message.strip()

        if message.lower().startswith("!play "):
            song = message[6:].strip()

            if not song:
                await self.highrise.chat("Masukkan judul lagu!")
                return

            self.queue.append(song)
            await self.highrise.chat(
                f"🎵 {song} masuk antrean!"
            )

        elif message.lower() == "!queue":
            if self.queue:
                songs = "\n".join(
                    f"{i+1}. {song}"
                    for i, song in enumerate(self.queue)
                )
                await self.highrise.chat(
                    f"🎶 Antrean lagu:\n{songs}"
                )
            else:
                await self.highrise.chat(
                    "Antrean masih kosong."
                )

        elif message.lower() == "!skip":
            if self.queue:
                song = self.queue.pop(0)
                await self.highrise.chat(
                    f"⏭️ Dilewati: {song}"
                )
            else:
                await self.highrise.chat(
                    "Tidak ada lagu untuk dilewati."
                )

        elif message.lower() == "!stop":
            self.queue.clear()
            await self.highrise.chat(
                "⏹️ Antrean sudah dikosongkan!"
            )

        elif message.lower() == "!help":
            await self.highrise.chat(
                "🎧 Commands: !play, !queue, !skip, !stop"
            )
