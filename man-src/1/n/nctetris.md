---
title: "nctetris(1)"
name: "nctetris"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nctetris/"
description: "nctetris – Тетрис in the terminal"
---

<p>nctetris – Тетрис in the terminal</p> <h2>SYNOPSIS</h2>
<pre><code>nctetris [-h|--help] [-l loglevel]</code></pre><h2>DESCRIPTION</h2>
<p><b>nctetris</b> implements a Tetris clone using Notcurses.</p>
<p>The goal is to complete horizontal lines, without allowing tetriminos to reach the top of the screen. The falling tetrimino can be rotated counter- clockwise with the 'z' key, and clockwise with the 'x' key. The tetrimino can be moved left and right with 'h' and 'l', respectively. It can be moved down with 'j'. The arrow keys can also be used. Quit with 'q'.</p> <h2>OPTIONS</h2>
<p><b>-h</b>: Show help and exit.</p>
<p><b>-l loglevel</b>: Log everything (high log level) or nothing (log level 0) to stderr.</p> <h2>NOTES</h2>
<p>Optimal display requires a terminal advertising the <b>rgb</b> <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) capability, or that the environment variable <b>COLORTERM</b> is defined to <b>24bit</b> (and that the terminal honors RGB escapes), along with a good fixed-width font with good coverage of the Unicode Block Drawing Characters.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
