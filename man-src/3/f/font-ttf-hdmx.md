---
title: "Font::TTF::Hdmx(3)"
name: "font-ttf-hdmx"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-hdmx/"
description: "Font::TTF::Hdmx – Horizontal device metrics"
---

<p>Font::TTF::Hdmx – Horizontal device metrics</p> <h2>DESCRIPTION</h2>
<p>The table consists of an hash of device metric tables indexed by the ppem for that subtable. Each subtable consists of an array of advance widths in pixels for each glyph at that ppem (horizontally).</p> <h2>INSTANCE VARIABLES</h2>
<p>Individual metrics are accessed using the following referencing:</p>

<pre>    $f-&gt;{'hdmx'}{$ppem}[$glyph_num]
</pre>
<p>In addition there is one instance variable:</p>
<dl> 
<dt>Num</dt> 
<dd>Number of device tables.</dd>
</dl> <h3>METHODS</h3> <h3>$t-&gt;read</h3>
<p>Reads the table into data structures</p> <h3>$t-&gt;out($fh)</h3>
<p>Outputs the device metrics for this font</p> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h3>$t-&gt;tables_do(&amp;func)</h3>
<p>For each subtable it calls &amp;sub($ref, $ppem)</p> <h3>$t-&gt;XML_element($context, $depth, $key, $value)</h3>
<p>Outputs device metrics a little more tidily</p> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
