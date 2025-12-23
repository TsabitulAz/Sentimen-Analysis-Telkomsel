import importlib.util
import subprocess
import sys
import csv
from google_play_scraper import app, reviews, Sort, reviews_all

package_name = 'google-play-scraper'

if importlib.util.find_spec(package_name) is None:
    print(f"Menginstal {package_name} ...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])

app_id = 'com.telkomsel.telkomselcm'
target_count = 15000

scrapreview_telkomsel = []
continuation_token = None

while len(scrapreview_telkomsel) < target_count:
    new_reviews, continuation_token = reviews(
        app_id,
        lang='id',
        country='id',
        sort=Sort.MOST_RELEVANT,
        count=200,
        continuation_token=continuation_token
    )
    scrapreview_telkomsel.extend(new_reviews)

    if continuation_token is None:
        break

scrapreview_telkomsel = scrapreview_telkomsel[:target_count]

print(f"Total review yang diambil: {len(scrapreview_telkomsel)}")

# Simpan ke CSV
with open('ulasan_telkomsel.csv', mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Review'])

    for review in scrapreview_telkomsel:
        writer.writerow([review['content']])

print("Data berhasil disimpan ke 'ulasan_telkomsel.csv'")