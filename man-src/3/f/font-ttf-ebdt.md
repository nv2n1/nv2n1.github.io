---
title: "Font::TTF::EBDT(3)"
name: "font-ttf-ebdt"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-ebdt/"
description: "Font::TTF::EBDT – Embeeded Bitmap Data Table"
---

<p>Font::TTF::EBDT – Embeeded Bitmap Data Table</p> <h2>DESCRIPTION</h2>
<p>Contains the metrics and bitmap image data.</p> <h2>INSTANCE VARIABLES</h2>
<p>Only has 'bitmap' instance variable. It is an array of assosiative array keyed by glyph-id. The element is an object which consists of metric information and image data.</p>
<dl> 
<dt>bitmap object</dt> 

</dl> <dl> 
<dt>format</dt> 
<dd>Only 7 is supported.</dd> 
<dt>height</dt> 
 
<dt>width</dt> 
 
<dt>horiBearingX</dt> 
 
<dt>horiBearingY</dt> 
 
<dt>horiAdvance</dt> 
 
<dt>vertBearingX</dt> 
 
<dt>vertBearingY</dt> 
 
<dt>vertAdvance</dt> 
 
<dt>imageData</dt> 

</dl>  <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the embedded bitmap data from the TTF file into memory. This routine should be called _after_ {'EBLC'}-&gt;read.</p> <h3>$t-&gt;update</h3>
<p>Update EBLC information using EBDT data.</p> <h3>$t-&gt;out($fh)</h3>
<p>Outputs the bitmap data of embedded bitmap for this font.</p> <h2>BUGS</h2>
<p>Only Format 7 is implemented. XML output is not supported (yet).</p> <h2>AUTHOR</h2>
<p>NIIBE Yutaka &lt;mailto:gniibe@fsij.org&gt;. This was written at the CodeFest Akihabara 2006 hosted by FSIJ.</p>
<p>?? patch sent with licensing requirements or not?</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
