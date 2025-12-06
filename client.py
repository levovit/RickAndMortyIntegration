import aiohttp


class RickAndMortyClient:
    def __init__(self, base_url: str = "https://rickandmortyapi.com/api"):
        self.base_url = base_url
        self.session = None

    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()

    async def _fetch_all_pages(self, endpoint: str) -> list[dict]:
        all_data = []
        url = f"{self.base_url}/{endpoint}"
        
        while url:
            async with self.session.get(url) as response:
                data = await response.json()
                all_data.extend(data.get("results", []))
                url = data.get("info", {}).get("next")
        
        return all_data

    async def get_all_characters(self) -> list[dict]:
        return await self._fetch_all_pages("character")

    async def get_all_locations(self) -> list[dict]:
        return await self._fetch_all_pages("location")

    async def get_all_episodes(self) -> list[dict]:
        return await self._fetch_all_pages("episode")
