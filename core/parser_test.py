from bs4 import BeautifulSoup
mock_html = """
<html>
    <head>
        <title>SoundScrape - Top Hits</title>
    </head>
    <body>
        <div class="track-container">
            <h1 class="artist-name">Linkin Park</h1>
            <h2 class="track-title">Numb</h2>
            <p class="bpm">110 BPM</p>
            <audio controls>
                <source src="https://example.com/audio/numb.mp3" type="audio/mpeg">
            </audio>
            <a href="https://example.com/download/numb.mp3" class="download-btn">Download Track</a>
        </div>
    </body>
</html>
"""

bs4_obj = BeautifulSoup(mock_html, 'lxml')

#print(bs4_obj.prettify())
"""
print(bs4_obj.title.get_text(strip="True"))

#print(bs4_obj.find(class_ = "artist-name").get_text(strip="True"))
print(bs4_obj.select_one('.artist-name').get_text(strip="True"))

#print(bs4_obj.find(class_ = "track-title").get_text(strip="True"))
print(bs4_obj.select_one('.track-title').get_text(strip="True"))

tag = bs4_obj.find('a')
print(tag['href'])
"""
mock_html_2 = """
<div class="playlist-container">
    <div class="song-card">
        <h2 class="title">Khuda Jaane</h2>
        <a href="/download/123" class="btn-download">Download MP3</a>
    </div>
    <div class="song-card">
        <h2 class="title">Tum Hi Ho</h2>
        <a href="/download/456" class="btn-download">Download MP3</a>
    </div>
</div>
"""

bs4_obj2 = BeautifulSoup(mock_html_2, 'lxml')

#print(bs4_obj2.prettify())

list_of_anchors = bs4_obj2.select('.song-card a')

for anchor in list_of_anchors:
    href_tag = anchor['href']
    print(href_tag)