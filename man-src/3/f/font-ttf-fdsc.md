---
title: "Font::TTF::Fdsc(3)"
name: "font-ttf-fdsc"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-fdsc/"
description: "Font::TTF::Fdsc – Font Descriptors table in a font"
---

<p>Font::TTF::Fdsc – Font Descriptors table in a font</p>  <h2>INSTANCE VARIABLES</h2>
<dl> 
<dt>version</dt> 
 
<dt>descriptors</dt> 
<dd>Hash keyed by descriptor tags</dd>
</dl> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the table into memory</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes the table to a file either from memory or by copying</p> <h3>$t-&gt;print($fh)</h3>
<p>Prints a human-readable representation of the table</p> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Jonathan Kew &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
