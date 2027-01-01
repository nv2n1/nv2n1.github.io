---
title: "Font::TTF::Vhea(3)"
name: "font-ttf-vhea"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-vhea/"
description: "Font::TTF::Vhea – Vertical Header table"
---

<p>Font::TTF::Vhea – Vertical Header table</p> <h2>DESCRIPTION</h2>
<p>This is a simple table with just standards specified instance variables</p> <h2>INSTANCE VARIABLES</h2>
<pre>    version
    Ascender
    Descender
    LineGap
    advanceHeightMax
    minTopSideBearing
    minBottomSideBearing
    yMaxExtent
    caretSlopeRise
    caretSlopeRun
    metricDataFormat
    numberOfVMetrics
</pre> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the table into memory as instance variables</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes the table to a file either from memory or by copying.</p> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h3>$t-&gt;update</h3>
<p>Updates various parameters in the hhea table from the hmtx table, assuming the &quot;hmtx&quot; table is dirty.</p> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
