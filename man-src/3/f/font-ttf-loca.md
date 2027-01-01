---
title: "Font::TTF::Loca(3)"
name: "font-ttf-loca"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-loca/"
description: "Font::TTF::Loca – the Locations table, which is intimately tied to the glyf table"
---

<p>Font::TTF::Loca – the Locations table, which is intimately tied to the glyf table</p> <h2>DESCRIPTION</h2>
<p>The location table holds the directory of locations of each glyph within the glyf table. Due to this relationship and the unimportance of the actual locations when it comes to holding glyphs in memory, reading the location table results in the creation of glyph objects for each glyph and stores them here. So if you are looking for glyphs, do not look in the &quot;glyf&quot; table, look here instead.</p>
<p>Things get complicated if you try to change the glyph list within the one table. The recommendation is to create another clean location object to replace this table in the font, ensuring that the old table is read first and to transfer or copy glyphs across from the read table to the new table.</p> <h2>INSTANCE VARIABLES</h2>
<p>The instance variables do not start with a space</p>
<dl> 
<dt>glyphs</dt> 
<dd>An array of glyph objects for each glyph.</dd> 
<dt>glyphtype</dt> 
<dd>A string containing the class name to create for each new glyph. If empty, defaults to Font::TTF::Glyph.</dd>
</dl> <h2>METHODS</h2> <h3>$t-&gt;new</h3>
<p>Creates a new location table making sure it has a glyphs array</p> <h3>$t-&gt;read</h3>
<p>Reads the location table creating glyph objects (Font::TTF::Glyph) for each glyph allowing their later reading.</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes the location table out to $fh. Notice that not having read the location table implies that the glyf table has not been read either, so the numbers in the location table are still valid. Let's hope that &quot;maxp/numGlyphs&quot; and &quot;head/indexToLocFmt&quot; haven't changed otherwise we are in big trouble.</p>
<p>The function uses the OUTLOC location in the glyph calculated when the glyf table was attempted to be output.</p> <h3>$t-&gt;out_xml($context, $depth)</h3>
<p>No need to output a loca table, this is dynamically generated</p> <h3>$t-&gt;glyphs_do(&amp;func)</h3>
<p>Calls func for each glyph in this location table in numerical order:</p>

<pre>    &amp;func($glyph, $glyph_num)
</pre> <h2>BUGS</h2>
<p>None known</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
