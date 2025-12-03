import json
import requests

class CoreFabric:
    def __init__(self):
        self.chosen_version = "1.21.10"
        self.versions = []
        self.loader = "0.18.1"
        self.installer = "1.1.0"
        self.FABRIC_META = "https://meta.fabricmc.net/v2/"

    def update(self):
        url_version = self.FABRIC_META + "versions/game/"
        url_loader = self.FABRIC_META + "versions/loader/" + self.chosen_version
        url_installer = self.FABRIC_META + "versions/installer/"

        for index, url in enumerate([url_version, url_loader, url_installer]):
            response = json.loads(requests.get(url).content)
            if index == 0:
                for i in response:
                    if i["stable"]:
                        self.versions.append(i["version"])
                        self.chosen_version = self.versions[0]
            elif index == 1:
                self.loader = response[0]["loader"]["version"]
            elif index == 2:
                self.installer = response[0]["version"]


    def download(self, save_path):
        url = self.FABRIC_META + "versions/loader/" + self.chosen_version + "/" + self.loader + "/" + self.installer + "/server/jar"
        with open(save_path + "fabric-server-mc." + self.chosen_version + "-loader." + self.loader + "-launcher." + self.installer + ".jar","wb") as f:
            file = requests.get(url).content
            f.write(file)

if __name__ == "__main__":
    core = CoreFabric()
    core.update()
    core.download("./output/")