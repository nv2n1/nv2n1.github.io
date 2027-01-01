---
title: "Font::TTF::Delta(3)"
name: "font-ttf-delta"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-delta/"
description: "Font::TTF::Delta – Opentype Device tables"
---

<p>Font::TTF::Delta – Opentype Device tables</p> <h2>DESCRIPTION</h2>
<p>Each device table corresponds to a set of deltas for a particular point over a range of ppem values.</p>
<dl> 
<dt>first</dt> 
<dd>The first ppem value in the range</dd> 
<dt>last</dt> 
<dd>The last ppem value in the range</dd> 
<dt>val</dt> 
<dd>This is an array of deltas corresponding to each ppem in the range between first and last inclusive.</dd> 
<dt>fmt</dt> 
<dd>This is the fmt used (log2 of number bits per value) when the device table was read. It is recalculated on output.</dd>
</dl> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new device table</p> <h3>read</h3>
<p>Reads a device table from the given IO object at the current location</p> <h3>out($fh, $style)</h3>
<p>Outputs a device table to the given IO object at the current location, or just returns the data to be output if $style != 0</p> <h3>$d-&gt;<b>signature()</b></h3>
<p>Returns a content based identifying string for this delta for compression purposes</p> <h3>$d-&gt;out_xml($context)</h3>
<p>Outputs a delta in XML</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
