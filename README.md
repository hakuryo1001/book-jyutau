# 粵謳

招子庸《粵謳》, with Jyutcitzi ruby, and Cecil Clementi’s 1904 introduction, prefaces, English translations, and notes.

The guitar-notation diagrams in Clementi’s introduction are omitted: the Archive.org OCR of those pages is not readable.

## Build

```shell
python3 scripts/build_book.py
xelatex -output-directory=out jyutau.tex
xelatex -output-directory=out jyutau.tex
```

Cover, from the `cover/` directory:

```shell
xelatex -output-directory=out cover.tex
```

The wrap uses a 0.752168 in spine for the 334-page interior (KDP white paper, 0.002252 in per page).

`main.tex` remains the compact 10pt dump of the Chinese songs.
