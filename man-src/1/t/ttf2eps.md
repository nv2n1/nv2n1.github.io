---
title: "ttf2eps(1)"
name: "ttf2eps"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttf2eps/"
description: "ttf2eps – extract ttf file glyphs into an eps file."
---

<p>ttf2eps – extract ttf file glyphs into an eps file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ttf2eps [--all] {--name ps-name | --unicode hex | --unicode hex | --glyph num} ttf-fontfile</code></pre><h2>DESCRIPTION</h2>
<p><b>ttf2eps</b> reads the specified true-type file and extracts the indicated glyphs into an eps file. Each file is named for the character extracted (according to the 'post' table). Multiple glyphs may be extracted at a time, either by specifying the character's name, it's unicode encoding, or it's true type glyph number. All the glyphs may be extracted by using [<b>--all</b>].</p>
<p>Files are created in the current directory.</p>
<p>Some meta-information is provided in comments inside each .eps file, for example the character's width, the font's ascent, descent and number of units per em.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fontforge/">fontforge</a></b>(1) <b>acorn2sfd</b>(1) <b>showttf</b>(1)</p> <h2>AUTHORS</h2>
<p><b>ttf2eps</b> was written by by George Williams &lt;gww@silcom.com&gt;.</p>
<p>FontForge is currently maintained by the FontForge development team. See /usr/share/doc/fontforge/AUTHORS for a comprehensive list of contributors.</p>
