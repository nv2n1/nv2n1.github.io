---
title: "pango-segmentation(1)"
name: "pango-segmentation"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pango-segmentation/"
description: "pango-segmentation – Pango text segmentation"
---

<p>pango-segmentation - Pango text segmentation</p> <h2>SYNOPSIS</h2>
<pre><code>pango-segmentation [OPTIONS...] [FILE]</code></pre><h2>DESCRIPTION</h2>
<p><b>pango-segmentation</b> shows text boundaries determined by Pango.</p>
<p>These can be graphemes (cursor positions), words boundaries, word starts and ends, line break possibilities, sentence boundaries, or sentence starts and ends.</p> <h2>HELP OPTIONS</h2>
<p><b>-h, --help</b></p> <p>Show help options.</p><p><b>--version</b></p> <p>Print the command's version and exit.</p><h2>APPLICATION OPTIONS</h2>
<p><b>--text=STRING</b></p> <p>Text to display (instead of <b>FILE</b>).</p><p><b>--kind=KIND</b></p> <p>The boundary to show. <b>KIND</b> can be one of grapheme, word, words, line, sentence, sentences. (default: grapheme).</p>
