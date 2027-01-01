---
title: "Font::TTF::Fmtx(3)"
name: "font-ttf-fmtx"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-fmtx/"
description: "Font::TTF::Fmtx – Font Metrics table"
---

<p>Font::TTF::Fmtx – Font Metrics table</p> <h2>DESCRIPTION</h2>
<p>This is a simple table with just standards specified instance variables</p> <h2>INSTANCE VARIABLES</h2>
<pre>    version
    glyphIndex
    horizontalBefore
    horizontalAfter
    horizontalCaretHead
    horizontalCaretBase
    verticalBefore
    verticalAfter
    verticalCaretHead
    verticalCaretBase
</pre> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the table into memory as instance variables</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes the table to a file either from memory or by copying.</p> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Jonathan Kew &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
