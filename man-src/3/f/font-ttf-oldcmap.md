---
title: "Font::TTF::OldCmap(3)"
name: "font-ttf-oldcmap"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-oldcmap/"
description: "Font::TTF::OldCmap – Character map table"
---

<p>Font::TTF::OldCmap – Character map table</p>
<p>This module is deprecated</p> <h2>DESCRIPTION</h2>
<p>Looks after the character map. The primary structure used for handling a cmap is the Font::TTF::Segarr which handles the segmented arrays of format 4 tables, and in a simpler form for format 0 tables.</p>
<p>Due to the complexity of working with segmented arrays, most of the handling of such arrays is via methods rather than via instance variables.</p>
<p>One important feature of a format 4 table is that it always contains a segment with a final address of 0xFFFF. If you are creating a table from scratch this is important (although Font::TTF::Segarr can work quite happily without it).</p> <h2>INSTANCE VARIABLES</h2>
<p>The instance variables listed here are not preceded by a space due to their emulating structural information in the font.</p>
<dl> 
<dt>Num</dt> 
<dd>Number of subtables in this table</dd> 
<dt>Tables</dt> 
<dd>An array of subtables ([0..Num-1])</dd>
</dl>
<p>Each subtables also has its own instance variables which are, again, not preceded by a space.</p>
<dl> 
<dt>Platform</dt> 
<dd>The platform number for this subtable</dd> 
<dt>Encoding</dt> 
<dd>The encoding number for this subtable</dd> 
<dt>Format</dt> 
<dd>Gives the stored format of this subtable</dd> 
<dt>Ver</dt> 
<dd>Gives the version (or language) information for this subtable</dd> 
<dt>val</dt> 
<dd>This points to a Font::TTF::Segarr which contains the content of the particular subtable.</dd>
</dl> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the cmap into memory. Format 4 subtables read the whole subtable and fill in the segmented array accordingly.</p>
<p>Format 2 subtables are not read at all.</p> <h3>$t-&gt;ms_lookup($uni)</h3>
<p>Given a Unicode value in the MS table (Platform 3, Encoding 1) locates that table and looks up the appropriate glyph number from it.</p> <h3>$t-&gt;find_ms</h3>
<p>Finds the Microsoft Unicode table and sets the &quot;mstable&quot; instance variable to it if found. Returns the table it finds.</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes out a cmap table to a filehandle. If it has not been read, then just copies from input file to output</p> <h3>@map = $t-&gt;reverse([$num])</h3>
<p>Returns a reverse map of the table of given number or the Microsoft cmap. I.e. given a glyph gives the Unicode value for it.</p> <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>No support for format 2 tables (MBCS)</dd>
</dl> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
