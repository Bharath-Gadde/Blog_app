import tomllib
import toml
import shutil
import os
from datetime import datetime

current_datetime = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

DEFAULT_TOML = "D:/django_project/config.toml"
USER_TOML = "C:/Users/bhara/OneDrive/Desktop/Example/user.toml"
OUTPUT_TOML = "C:/Users/bhara/OneDrive/Desktop/output_log_and_backup_files_folder/merged_output.toml"
LOG_FILE = f"C:/Users/bhara/OneDrive/Desktop/output_log_and_backup_files_folder/toml_merge_log_{current_datetime}.txt"
DEFAULT_BACKUP_FILE = f"C:/Users/bhara/OneDrive/Desktop/output_log_and_backup_files_folder/bkp_{current_datetime}_default_config.toml"
USER_BACKUP_FILE = f"C:/Users/bhara/OneDrive/Desktop/output_log_and_backup_files_folder/bkp_{current_datetime}_user_config.toml"

'''bkp_(datetimedd-mm-yy time)_(default/User)_(config.toml) - Backup files format ,No spaces in file name
toml_merge_log_(datetimedd-mm-yy time).txt
Log and output folder'''


def merge_dicts(default_data, user_data, path=""):
    merged = {}

    for key, default_value in default_data.items():
        current_path = f"{path}.{key}" if path else key

        # Case 1: Key not in user file → keep default
        if key not in user_data:
            merged[key] = default_value
            continue

        user_value = user_data[key]

        # Case 2: Nested tables (dicts)
        #if isinstance(default_value, dict) and isinstance(user_value, dict):
        #    merged[key] = merge_dicts(default_value, user_value, current_path)

        # Case 3: Same type → update with user value
        if type(default_value) == type(user_value):
            merged[key] = user_value
            if default_value != user_value:
                log_action(f"'{current_path}' default value {default_value} updated with user value: {user_value} ")

        # Case 4: Type mismatch → update with user value
        else:
            merged[key] = default_value
            log_action(f"'{current_path}' type mismatch - default value {default_value} updated with user value: {user_value} ")

    return merged


def load_toml(filepath):
    with open(filepath, "rb") as f:
        return tomllib.load(f)


def write_toml(filepath, data):
    with open(filepath, "w") as f:
        toml.dump(data, f)


def log_action(message):
    with open(LOG_FILE, "a") as log:
        log.write(f"{current_datetime} - {message}\n")



def main():
    # 1️ Backup the default file and user file
    shutil.copy(DEFAULT_TOML, DEFAULT_BACKUP_FILE)
    log_action(f"Backup of default.toml {DEFAULT_TOML} created as '{DEFAULT_BACKUP_FILE}'")

    shutil.copy(USER_TOML, USER_BACKUP_FILE)
    log_action(f"Backup of user.toml {USER_TOML} created as '{USER_BACKUP_FILE}'")

    # 2️ Load both TOML files
    default_data = load_toml(DEFAULT_TOML)
    user_data = load_toml(USER_TOML)

    # 3️ Check if both TOML files are same → skip
    if default_data == user_data:
        log_action("Both TOML files are identical -> skipped merging.")
        print(" Both TOML files are same. Skipping merge.")
        return

    # 4️ Merge process
    merged_data = merge_dicts(default_data, user_data)

    # 5️ Write output TOML
    write_toml(OUTPUT_TOML, merged_data)
    log_action(f"Merged TOML written to '{OUTPUT_TOML}'")
    print(f" Merging completed! Output written to '{OUTPUT_TOML}' and log updated.")


if __name__ == "__main__":
    # Clear previous log
    if os.path.exists(LOG_FILE):
        os.remove(LOG_FILE)
    main()
