from urllib.request import urlopen
import json

FABRIC_META = "https://meta.fabricmc.net/v2/"
SAVE_PATH = "./output/"

available_games = []
available_loaders = []
available_installers = []

chosen_version = "1.21.10"
chosen_loader = "0.18.1"
chosen_installer = "1.1.0"

def download_server():
    url = FABRIC_META + "/versions/loader/" + chosen_version + "/" + chosen_loader + "/" + chosen_installer + "/server/jar"
    print(url)
    with urlopen(url) as f:
        data = f.read()

    with open(SAVE_PATH +"fabric-server-mc." + chosen_version + "-loader." + chosen_loader + "-launcher." + chosen_installer + ".jar", "wb") as f:
        f.write(data)


def update_version_game():
    url = FABRIC_META + "/versions/game"

    with urlopen(url) as f:
        data = f.read()
    json_data = json.loads(data)
    for game in json_data:
        if game["stable"]:
            available_games.append(game)
    print(available_games)

def update_version_loader():
    url = FABRIC_META + "/versions/loader/" + chosen_version
    with urlopen(url) as f:
        data = f.read()
        json_data = json.loads(data)
        chosen_loader_new = json_data[1]["loader"]["version"]
        print(chosen_loader_new)
        return chosen_loader_new

#download_server(version="1.21.10", loader="0.18.1", installer="1.1.0")

if __name__ == "__main__":
    #update_version_game()
    chosen_loader = update_version_loader()
    #download_server()