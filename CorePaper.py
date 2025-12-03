import json
import requests
import re

class CorePaper:
    def __init__(self):
        self.versions = []
        self.chosen_version = ""
        self.PAPER_API = "https://fill.papermc.io/graphql"

    def update(self):
        body = """
        query LatestVersion {
            project(key: "paper") {
                versions (last: 100) {
                    nodes {
                        key
                    }       
                }
            }
        }       
        """
        response = requests.post(self.PAPER_API, json={"query": body})
        response_content = response.content
        for item in json.loads(response_content)["data"]["project"]["versions"]["nodes"]:
            key = item["key"]
            regexp = re.compile('[a-zA-z]')
            if not regexp.search(key):
                self.versions.append(key)

    def download(self, save_path):
        body = """ 
            query LatestStableBuild {
                project(key: "paper") {
                    version (key: "1.21.10") {
                        builds (last: 1, filterBy:  {channels: [STABLE]}) {
                            nodes {
                                downloads {
                                    name
                                    url
                                }
                            }
                        }
                    }
                }
            }
        """
        response = requests.post(self.PAPER_API, json={"query": body})
        response_content = json.loads(response.content)
        data_root = response_content["data"]["project"]["version"]["builds"]["nodes"][0]["downloads"][0]
        file_name = data_root["name"]
        file_url = data_root["url"]
        with open(save_path + file_name, "wb") as f:
            file = requests.get(file_url)
            f.write(file.content)

if __name__ == "__main__":
    core_paper = CorePaper()
    core_paper.update()
    core_paper.download("./output/")