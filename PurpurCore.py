import json
import requests

class PurpurCore:
    def __init__(self):
        self.versions = []
        self.chosen_version = ""
        self.latest_build = ""
        self.PURPUR_API = "https://api.purpurmc.org/v2/purpur/"

    def update(self):
        response = json.loads(requests.get(url=self.PURPUR_API).content)
        self.versions = response["versions"]
        self.chosen_version = self.versions[-1]
        response_2 = json.loads(requests.get(url=self.PURPUR_API + self.chosen_version).content)
        self.latest_build = response_2["builds"]["latest"]


    def download(self, save_path):
        response = requests.get(url=self.PURPUR_API + self.chosen_version + "/latest/download")
        with open(save_path + f"purpur-{self.chosen_version}-{self.latest_build}.jar", "wb") as f:
            file = response.content
            f.write(file)


if __name__ == "__main__":
    purpurCore = PurpurCore()
    purpurCore.update()
    purpurCore.download("./output/")