import asyncio
import json
from client import RickAndMortyClient


async def main():
    async with RickAndMortyClient() as client:
        characters = await client.get_all_characters()
        locations = await client.get_all_locations()
        episodes = await client.get_all_episodes()

        with open("characters.json", "w", encoding="utf-8") as f:
            json.dump(characters, f, indent=2, ensure_ascii=False)

        with open("locations.json", "w", encoding="utf-8") as f:
            json.dump(locations, f, indent=2, ensure_ascii=False)

        with open("episodes.json", "w", encoding="utf-8") as f:
            json.dump(episodes, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    asyncio.run(main())

