"""Compare Instagram followers vs following from a local Meta data export .zip file."""

import argparse
import glob
import json
import os
import sys
import tempfile
import zipfile


def pick_zip_file():
    import tkinter as tk
    from tkinter import filedialog

    root = tk.Tk()
    root.withdraw()
    path = filedialog.askopenfilename(
        title="Select the Instagram/Meta data export .zip file",
        filetypes=[("Zip files", "*.zip")],
    )
    root.destroy()
    if not path:
        print("No file selected, exiting.")
        sys.exit(1)
    return path


def extract_zip(zip_path, dest_dir):
    with zipfile.ZipFile(zip_path) as zf:
        zf.extractall(dest_dir)


def find_connections_folder(extracted_root):
    matches = glob.glob(
        os.path.join(extracted_root, '**', 'connections', 'followers_and_following'),
        recursive=True,
    )
    if not matches:
        raise FileNotFoundError(
            f"followers_and_following folder not found inside the zip (looked under {extracted_root})"
        )
    return matches[0]


def _extract_username(item):
    # Instagram has used a few different export formats over time
    title = item.get('title')
    if title:
        return title
    for entry in item.get('string_list_data', []):
        value = entry.get('value')
        if value:
            return value
        href = entry.get('href')
        if href:
            return href.rstrip('/').split('/')[-1]
    return None


def load_usernames(filepath):
    with open(filepath, encoding='utf-8') as f:
        data = json.load(f)

    list_data = next((v for v in data.values() if isinstance(v, list)), []) if isinstance(data, dict) else data

    usernames, skipped = [], 0
    for item in list_data:
        username = _extract_username(item)
        if username:
            usernames.append(username)
        else:
            skipped += 1

    if skipped:
        print(f"  Warning: skipped {skipped} unrecognized entries in {os.path.basename(filepath)}")

    return set(usernames)


def load_all_followers_files(folder):
    files = sorted(glob.glob(os.path.join(folder, 'followers*.json')))
    if not files:
        raise FileNotFoundError(f"No followers*.json file found in {folder}")
    all_usernames = set()
    for fpath in files:
        all_usernames |= load_usernames(fpath)
    return all_usernames


def parse_args():
    parser = argparse.ArgumentParser(description="Compare Instagram followers vs following from a Meta export zip.")
    parser.add_argument('zip_path', nargs='?', default=None, help="Path to the Meta data export .zip file")
    return parser.parse_args()


def main():
    args = parse_args()
    zip_path = args.zip_path or pick_zip_file()

    if not os.path.isfile(zip_path):
        print(f"File not found: {zip_path}")
        sys.exit(1)

    with tempfile.TemporaryDirectory() as tmp_dir:
        print(f"Extracting {zip_path} ...")
        extract_zip(zip_path, tmp_dir)

        conn_folder = find_connections_folder(tmp_dir)
        print(f"Connections folder: {conn_folder}")
        print(f"Contents: {os.listdir(conn_folder)}")

        following = load_usernames(os.path.join(conn_folder, 'following.json'))
        followers = load_all_followers_files(conn_folder)

    not_following_back = sorted(following - followers)  # you follow, they don't follow back
    not_followed_back = sorted(followers - following)    # they follow you, you don't follow back

    print(f"\nFollowing: {len(following)}")
    print(f"Followers: {len(followers)}")

    print(f"\n--- Not following you back ({len(not_following_back)}) ---")
    for u in not_following_back:
        print(u)

    print(f"\n--- You don't follow back ({len(not_followed_back)}) ---")
    for u in not_followed_back:
        print(u)

    return following, followers, not_following_back, not_followed_back


if __name__ == '__main__':
    main()
