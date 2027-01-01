---
title: "Font::TTF::Hmtx(3)"
name: "font-ttf-hmtx"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-hmtx/"
description: "Font::TTF::Hmtx – Horizontal Metrics"
---

<p>Font::TTF::Hmtx – Horizontal Metrics</p> <h2>DESCRIPTION</h2>
<p>Contains the advance width and left side bearing for each glyph. Given the compressability of the data onto disk, this table uses information from other tables, and thus must do part of its output during the output of other tables</p> <h2>INSTANCE VARIABLES</h2>
<p>The horizontal metrics are kept in two arrays by glyph id. The variable names do not start with a space</p>
<dl> 
<dt>advance</dt> 
<dd>An array containing the advance width for each glyph</dd> 
<dt>lsb</dt> 
<dd>An array containing the left side bearing for each glyph</dd>
</dl> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the horizontal metrics from the TTF file into memory</p> <h3>$t-&gt;numMetrics</h3>
<p>Calculates again the number of long metrics required to store the information here. Returns undef if the table has not been read.</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes the metrics to a TTF file. Assumes that the &quot;hhea&quot; has updated the numHMetrics from here</p> <h3>$t-&gt;update</h3>
<p>Updates the lsb values from the xMin from the each glyph</p> <h3>$t-&gt;out_xml($context, $depth)</h3>
<p>Outputs the table in XML</p> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
