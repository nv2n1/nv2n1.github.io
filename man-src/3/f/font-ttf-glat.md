---
title: "Font::TTF::Glat(3)"
name: "font-ttf-glat"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-glat/"
description: "Font::TTF::Glat – Hold glyph attributes"
---

<p>Font::TTF::Glat – Hold glyph attributes</p> <h2>DESCRIPTION</h2>
<p>Holds glyph attributes associated with each glyph.</p>
<dl> 
<dt>Version</dt> 
<dd>Table format version</dd> 
<dt>attribs</dt> 
<dd>An array of hashes. On array entry for each glyph id. Since the glyph attributes are usually in a sparse array, they are stored in a hash keyed by the attribute id and with the value as attribute value.</dd>
</dl> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
