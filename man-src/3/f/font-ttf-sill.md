---
title: "Font::TTF::Sill(3)"
name: "font-ttf-sill"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-sill/"
description: "Font::TTF::Sill – Graphite language mapping table"
---

<p>Font::TTF::Sill – Graphite language mapping table</p>  <h2>INSTANCE VARIABLES</h2>
<dl> 
<dt>version</dt> 
<dd>Table version number.</dd> 
<dt>langs</dt> 
<dd>Contains a hash where the key is the language id and the value is an array of language records</dd>
</dl> <h3>Language Records</h3>
<p>Each language record is itself an array of two values [fid, val]. fid is the feature id and is held as a long.</p> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
