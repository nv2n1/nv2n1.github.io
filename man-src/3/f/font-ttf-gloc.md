---
title: "Font::TTF::Gloc(3)"
name: "font-ttf-gloc"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-gloc/"
description: "Font::TTF::Gloc – Offsets into Glat table for the start of the attributes for each glyph"
---

<p>Font::TTF::Gloc – Offsets into Glat table for the start of the attributes for each glyph</p> <h2>DESCRIPTION</h2>
<p>The Gloc table is a bit like the Loca table only for Graphite glyph attributes. The table has the following elements:</p>
<dl> 
<dt>Version</dt> 
<dd>Table format version</dd> 
<dt>numAttrib</dt> 
<dd>Maximum number of attributes associated with a glyph.</dd> 
<dt>locations</dt> 
<dd>An array of offsets into the Glat table for the start of each glyph</dd> 
<dt>names</dt> 
<dd>If defined, an array of name table name ids indexed by attribute number.</dd>
</dl> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
