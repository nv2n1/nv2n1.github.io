---
title: "Font::TTF::Prop(3)"
name: "font-ttf-prop"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-prop/"
description: "Font::TTF::Prop – Glyph Properties table in a font"
---

<p>Font::TTF::Prop – Glyph Properties table in a font</p>  <h2>INSTANCE VARIABLES</h2>
<dl> 
<dt>version</dt> 
 
<dt>default</dt> 
 
<dt>lookup</dt> 
<dd>Hash of property values keyed by glyph number</dd> 
<dt>lookupFormat</dt> 

</dl> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the table into memory</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes the table to a file either from memory or by copying</p> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h3>$t-&gt;print($fh)</h3>
<p>Prints a human-readable representation of the table</p> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Jonathan Kew &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
