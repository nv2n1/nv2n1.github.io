---

title: "fontlint(1)"
name: "fontlint"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fontlint/"
description: "fontlint – check a font"
---

<p><b>fontlint - check a font</b></p> <h2>SYNOPSIS</h2>
<pre><code>fontlint fontfile ...</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>fontlint</b> loads a font (or more than one), which may be in any format <i><a href="/docs/linux/man/1-fontforge/">fontforge</a></i>(1) can read, and checks the font for certain common errors <br/> * Intersecting contours <br/> * Incorrectly oriented contours <br/> * Extrema not marked by points <br/> And for PostScript fonts: <br/> * Too many points in a glyph <br/> * Too many hints in a glyph <br/> * Bad glyph name</p>
 <h2>OPTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fontforge/">fontforge</a></b>(1)</p>
<p>The HTML version of the <i>fontforge</i> manual at: <br/> http://fontforge.sourceforge.net/</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2007 by George Williams (gww@silcom.com).</p>
