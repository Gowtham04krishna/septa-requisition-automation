import configparser
import os


def load_config(config_path=None):
    """
    Load SEPTA configuration.
    """

    if config_path is None:
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        config_path = os.path.join(project_root, "config.ini")

    if not os.path.exists(config_path):
        raise FileNotFoundError(
            f"Config file not found:\n{config_path}"
        )

    config = configparser.ConfigParser()
    config.read(config_path)

    septa = config["SEPTA"]

    return {
        "base_url": septa["BASE_URL"],
        "username": septa["USERNAME"],
        "password": septa["PASSWORD"],
        "output_file": septa["OUTPUT_FILE"],
        "folder_path": septa["FOLDER_PATH"],
    }