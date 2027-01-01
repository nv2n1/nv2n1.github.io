---
title: "Font::TTF::Anchor(3)"
name: "font-ttf-anchor"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-anchor/"
description: "Font::TTF::Anchor – Anchor points for GPOS tables"
---

<p>Font::TTF::Anchor – Anchor points for GPOS tables</p> <h2>DESCRIPTION</h2>
<p>The Anchor defines an anchor point on a glyph providing various information depending on how much is available, including such information as the co-ordinates, a curve point and even device specific modifiers.</p> <h2>INSTANCE VARIABLES</h2>
<dl> 
<dt>x</dt> 
<dd>XCoordinate of the anchor point</dd> 
<dt>y</dt> 
<dd>YCoordinate of the anchor point</dd> 
<dt>p</dt> 
<dd>Curve point on the glyph to use as the anchor point</dd> 
<dt>xdev</dt> 
<dd>Device table (delta) for the xcoordinate</dd> 
<dt>ydev</dt> 
<dd>Device table (delta) for the ycoordinate</dd> 
<dt>xid</dt> 
<dd>XIdAnchor for multiple master horizontal metric id</dd> 
<dt>yid</dt> 
<dd>YIdAnchor for multiple master vertical metric id</dd>
</dl> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new Anchor</p> <h3>read($fh)</h3>
<p>Reads the anchor from the given file handle at that point. The file handle is left at an arbitrary read point, usually the end of something!</p> <h3>out($fh, $style)</h3>
<p>Outputs the Anchor to the given file handle at this point also addressing issues of deltas. If $style is set, then no output is sent to the file handle. The return value is the output string.</p> <h3>$a-&gt;out_xml($context)</h3>
<p>Outputs the anchor in XML</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
