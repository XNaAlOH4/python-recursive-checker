# Recursive path finder

This was made to help me find out where all the metadata is stored in pytubefix

### How to use example with pytubefix
```python
from pytubefix import YouTube
from recurse_checker import printDeepTree

url = "url"
yt = YouTube(url, use_oauth=True)

printDeepTree(yt.vid_details, '<Title>', 25)
```

