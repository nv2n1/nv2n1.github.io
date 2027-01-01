---
title: "Font::TTF::Glyf(3)"
name: "font-ttf-glyf"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-glyf/"
description: "Font::TTF::Glyf – The Glyf data table"
---

<p>Font::TTF::Glyf – The Glyf data table</p> <h2>DESCRIPTION</h2>
<p>This is a stub table. The real data is held in the loca table. If you want to get a glyf look it up in the loca table as &quot;$f-&quot;{'loca'}{'glyphs'}[$num]&gt;. It will not be here!</p>
<p>The difference between reading this table as opposed to the loca table is that reading this table will cause updated glyphs to be written out rather than just copying the glyph information from the input file. This causes font writing to be slower. So read the glyf as opposed to the loca table if you want to change glyf data. Read the loca table only if you are just wanting to read the glyf information.</p>
<p>This class is used when writing the glyphs though.</p> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the &quot;loca&quot; table instead!</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes out all the glyphs in the parent's location table, calculating a new output location for each one.</p> <h3>$t-&gt;out_xml($context, $depth)</h3>
<p>Outputs all the glyphs in the glyph table just where they are supposed to be output!</p> <h3>$t-&gt;XML_start($context, $tag, %attrs)</h3>
<p>Pass control to glyphs as they occur</p> <h3>$t-&gt;XML_end($context, $tag, %attrs)</h3>
<p>Collect up glyphs and put them into the loca table</p> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
