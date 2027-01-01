---
title: "Font::TTF::EBLC(3)"
name: "font-ttf-eblc"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-eblc/"
description: "Font::TTF::EBLC – Embeeded Bitmap Location Table"
---

<p>Font::TTF::EBLC – Embeeded Bitmap Location Table</p> <h2>DESCRIPTION</h2>
<p>Contains the sizes and glyph ranges of bitmaps, and the offsets to glyph bitmap data in indexSubTables for EBDT.</p>
<p>Possibly contains glyph metrics information.</p> <h2>INSTANCE VARIABLES</h2>
<p>The information specified '<b>(R)</b>ead only' is read only, those are calculated from EBDT, when it is 'update'-ed.</p>
<dl> 
<dt>bitmapSizeTable</dt> 
<dd>An array of tables of following information</dd>
</dl> <dl> 
<dt>indexSubTableArrayOffset (R)</dt> 
 
<dt>indexTablesSize (R)</dt> 
 
<dt>numberOfIndexSubTables (R)</dt> 
 
<dt>colorRef</dt> 
 
<dt>hori</dt> 
 
<dt>vert</dt> 
 
<dt>startGlyphIndex (R)</dt> 
 
<dt>endGlyphIndex (R)</dt> 
 
<dt>ppemX</dt> 
 
<dt>ppemY</dt> 
 
<dt>bitDepth</dt> 
 
<dt>flags</dt> 

</dl> 
<dl> 
<dt>indexSubTableArray (R)</dt> 
<dd>An array which contains range information.</dd> 
<dt>indexSubTable (R)</dt> 
<dd>An array which contains offsets of EBDT table.</dd>
</dl> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the location information of embedded bitmap from the TTF file into memory</p> <h3>$t-&gt;out($fh)</h3>
<p>Outputs the location information of embedded bitmap for this font.</p> <h2>BUGS</h2>
<p>Only indexFormat ==1 is implemented. XML output is not supported (yet).</p> <h2>AUTHOR</h2>
<p>NIIBE Yutaka &lt;mailto:gniibe@fsij.org&gt;. This was written at the CodeFest Akihabara 2006 hosted by FSIJ.</p>
<p>Patch sent with licensing requirements??</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
