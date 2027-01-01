---
title: "Font::TTF::Vmtx(3)"
name: "font-ttf-vmtx"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-vmtx/"
description: "Font::TTF::Vmtx – Vertical Metrics"
---

<p>Font::TTF::Vmtx – Vertical Metrics</p> <h2>DESCRIPTION</h2>
<p>Contains the advance height and top side bearing for each glyph. Given the compressability of the data onto disk, this table uses information from other tables, and thus must do part of its output during the output of other tables</p> <h2>INSTANCE VARIABLES</h2>
<p>The vertical metrics are kept in two arrays by glyph id. The variable names do not start with a space</p>
<dl> 
<dt>advance</dt> 
<dd>An array containing the advance height for each glyph</dd> 
<dt>top</dt> 
<dd>An array containing the top side bearing for each glyph</dd>
</dl> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the vertical metrics from the TTF file into memory</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes the metrics to a TTF file. Assumes that the &quot;vhea&quot; has updated the numVMetrics from here</p> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
