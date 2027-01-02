---
title: "ncneofetch(1)"
name: "ncneofetch"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncneofetch/"
description: "ncneofetch – Generate low-effort posts for r/unixporn"
---

<p>ncneofetch – Generate low-effort posts for r/unixporn</p> <h2>SYNOPSIS</h2>
<pre><code>ncneofetch [-v]</code></pre><h2>DESCRIPTION</h2>
<p><b>ncneofetch</b> renders an image (typically a distribution logo) and displays some system information. It is a blatant ripoff of <b><a href="/docs/linux/man/1-neofetch/">neofetch</a>(1)</b> using <b>notcurses(3)</b>.</p> <h2>OPTIONS</h2>
<p><b>-v</b>: Increase verbosity.</p> <h2>NOTES</h2>
<p>Optimal display requires a terminal advertising the <b>rgb</b> <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) capability, or that the environment variable <b>COLORTERM</b> is defined to <b>24bit</b> (and that the terminal honors RGB escapes), along with a good monospaced font supporting the Unicode Block Drawing Characters.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-neofetch/">neofetch</a>(1)</b>, <b>notcurses(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
