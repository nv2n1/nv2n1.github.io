---
title: "Font::TTF::LTSH(3)"
name: "font-ttf-ltsh"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-ltsh/"
description: "Font::TTF::LTSH – Linear Threshold table"
---

<p>Font::TTF::LTSH – Linear Threshold table</p> <h2>DESCRIPTION</h2>
<p>Holds the linear threshold for each glyph. This is the ppem value at which a glyph's metrics become linear. The value is set to 1 if a glyph's metrics are always linear.</p> <h2>INSTANCE VARIABLES</h2>
<dl> 
<dt>glyphs</dt> 
<dd>An array of ppem values. One value per glyph</dd>
</dl> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the table</p> <h3>$t-&gt;out($fh)</h3>
<p>Outputs the LTSH to the given fh.</p> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
