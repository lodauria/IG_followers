# Instagram Followers vs Following Checker

A small python script for Colab notebook that tells you who doesn't follow you back on Instagram, and who you don't follow back — without ever entering your Instagram password in any script. It only reads the official data export Instagram generates for you.

## What it does

The script looks for the most recent Instagram data export in your Google Drive, reads the `following.json` and `followers_*.json` files, and compares the two lists. It prints:

- People you follow who don't follow you back
- People who follow you but you don't follow back

If a second, older export folder is also found in your Google Drive, the script additionally compares it against the most recent one and reports what changed:

- New and lost followers
- New and lost following

## Setup (one-time)

1. **Turn on the data export from Instagram.**
   Go to [Meta Accounts Center → Information and permissions](https://accountscenter.instagram.com/info_and_permissions/dyi/) and click **Create export**
   - Select your Instagram profile, export externally, Google Drive
   - Set the **destination to your own Google Drive** - this is the same Drive the Colab notebook will read from
   - Set the frequency to **repeating export** (e.g. weekly) so you don't have to request it manually every time
   - Under **Customize information**, select **ONLY** **"Followers and following"** - In this way the export will be fast and light
   - Date range: **All time**
   - Format: **JSON**
2. **Wait for the first export.** Instagram will create a folder in your Google Drive named something like `meta-2026-Aug-12-09-01-27`, containing your followers/following data. Future scheduled exports will create new folders automatically. After every completed export you will receive a notification by Meta.

## How to use the notebook

1. [Open the notebook](https://colab.research.google.com/drive/1mnFV56b5FYjzA4GIV2Ka617Utwg0LQlv?usp=sharing) in Google Colab
2. Run all. It will ask you to authorize access to your Google Drive — this is required to read the export files, and only you can see your own data
3. The script automatically finds the newest `meta-*` export folder
4. Check the printed results at the bottom of the output

## Local usage (alternative)

**Requirements:** Python installed on your machine

Create your Instagram data export with the option **Download on device**. After downloading the zip file from meta, run `python Instagram_followers_local.py <path/to/zip>`

## Result

Two lists printed in the notebook output:
- **Not following you back** — accounts you follow that don't follow you
- **You don't follow back** — accounts that follow you but you don't follow

No data leaves your own Google Drive/Colab session, and no Instagram credentials are ever used by the script.
