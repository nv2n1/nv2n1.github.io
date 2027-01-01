---
title: "Font::TTF::Post(3)"
name: "font-ttf-post"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-post/"
description: "Font::TTF::Post – Holds the Postscript names for each glyph"
---

<p>Font::TTF::Post – Holds the Postscript names for each glyph</p> <h2>DESCRIPTION</h2>
<p>Holds the postscript names for glyphs. Note that they are not held as an array, but as indexes into two lists. The first list is the standard Postscript name list defined by the TrueType standard. The second comes from the font directly.</p>
<p>Looking up a glyph from a Postscript name or a name from a glyph number is achieved through methods rather than variable lookup.</p>
<p>This class handles PostScript table types of 1, 2, 2.5 &amp; 3, but not version 4. Support for version 2.5 is as per Apple spec rather than MS.</p>
<p>The way to look up Postscript names or glyphs is:</p>

<pre>    $pname = $f-&gt;{'post'}{'VAL'}[$gnum];
    $gnum = $f-&gt;{'post'}{'STRINGS'}{$pname};
</pre> <h2>INSTANCE VARIABLES</h2>
<p>Due to different systems having different limitations, there are various class variables available to control what post table types can be written.</p>
<dl> 
<dt>$Font::TTF::Post::no25</dt> 
<dd>If set tells Font::TTF::Post::out to use table type 2 instead of 2.5 in case apps cannot handle version 2.5.</dd> 
<dt>VAL</dt> 
<dd>Contains an array indexed by glyph number of Postscript names. This is used when writing out a font.</dd> 
<dt>STRINGS</dt> 
<dd>An associative array of Postscript names mapping to the highest glyph with that name. These may not be in sync with VAL.</dd>
</dl>
<p>In addition there are the standard introductory variables defined in the standard:</p>

<pre>    FormatType
    italicAngle
    underlinePosition
    underlineThickness
    isFixedPitch
    minMemType42
    maxMemType42
    minMemType1
    maxMemType1
</pre> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the Postscript table into memory from disk</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes out a new Postscript name table from memory or copies from disk</p> <h3>$t-&gt;XML_element($context, $depth, $key, $val)</h3>
<p>Outputs the names as one block of XML</p> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>No support for type 4 tables</dd>
</dl> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
