---
title: "Font::TTF::GPOS(3)"
name: "font-ttf-gpos"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-gpos/"
description: "Font::TTF::GPOS – Support for Opentype GPOS tables in conjunction with TTOpen"
---

<p>Font::TTF::GPOS – Support for Opentype GPOS tables in conjunction with TTOpen</p> <h2>DESCRIPTION</h2>
<p>The GPOS table is one of the most complicated tables in the TTF spec and the corresponding data structure abstraction is also not trivial. While much of the structure of a GPOS is shared with a GSUB table via the Font::TTF::Ttopen</p> <h2>INSTANCE VARIABLES</h2>
<p>Here we describe the additions and lookup specific information for GPOS tables. Unfortunately there is no one abstraction which seems to work comfortable for all GPOS tables, so we will also examine how the variables are used for different lookup types.</p>
<p>The following are the values allowed in the ACTION_TYPE and MATCH_TYPE variables:</p>
<dl> 
<dt>ACTION_TYPE</dt> 
<dd>This can take any of the following values</dd>
</dl> <dl> 
<dt>a</dt> 
<dd>The ACTION is an array of anchor tables</dd> 
<dt>o</dt> 
<dd>Offset. There is no RULE array. The ADJUST variable contains a value record (see later in this description)</dd> 
<dt>v</dt> 
<dd>The ACTION is a value record.</dd> 
<dt>p</dt> 
<dd>Pair adjustment. The ACTION contains an array of two value records for the matched two glyphs.</dd> 
<dt>e</dt> 
<dd>Exit and Entry records. The ACTION contains an array of two anchors corresponding to the exit and entry anchors for the glyph.</dd> 
<dt>l</dt> 
<dd>Indicates a lookup based contextual rule as per the GSUB table.</dd>
</dl> 
<dl> 
<dt>MATCH_TYPE</dt> 
<dd>This can take any of the following values</dd>
</dl> <dl> 
<dt>g</dt> 
<dd>A glyph array</dd> 
<dt>c</dt> 
<dd>An array of class values</dd> 
<dt>o</dt> 
<dd>An array of coverage tables</dd>
</dl> 
<p>The following variables are added for Attachment Positioning Subtables:</p>
<dl> 
<dt>MATCH</dt> 
<dd>This contains an array of glyphs to match against for all RULES. It is much like having the same MATCH string in all RULES. In the cases it is used so far, it only ever contains one element.</dd> 
<dt>MARKS</dt> 
<dd>This contains a Mark array consisting of each element being a subarray of two elements:</dd>
</dl> <dl> 
<dt>CLASS</dt> 
<dd>The class that this mark uses on its base</dd> 
<dt>ANCHOR</dt> 
<dd>The anchor with which to attach this mark glyph</dd>
</dl> <p>The base table for mark to base, ligature or mark attachment positioning is structured with the ACTION containing an array of anchors corresponding to each attachment class. For ligatures, there is more than one RULE in the RULE array corresponding to each glyph in the coverage table.</p> <p>Other variables which are provided for informational purposes are:</p>
<dl> 
<dt>VFMT</dt> 
<dd>Value format for the adjustment of the glyph matched by the coverage table.</dd> 
<dt>VFMT2</dt> 
<dd>Value format used in pair adjustment for the second glyph in the pair</dd>
</dl> <h3>Value Records</h3>
<p>There is a subtype used in GPOS tables called a value record. It is used to adjust the position of a glyph from its default position. The value record is variable length with a bitfield at the beginning to indicate which of the following entries are included. The bitfield is not stored since it is recalculated at write time.</p>
<dl> 
<dt>XPlacement</dt> 
<dd>Horizontal adjustment for placement (not affecting other unattached glyphs)</dd> 
<dt>YPlacement</dt> 
<dd>Vertical adjustment for placement (not affecting other unattached glyphs)</dd> 
<dt>XAdvance</dt> 
<dd>Adjust the advance width glyph (used only in horizontal writing systems)</dd> 
<dt>YAdvance</dt> 
<dd>Adjust the vertical advance (used only in vertical writing systems)</dd> 
<dt>XPlaDevice</dt> 
<dd>Device table for device specific adjustment of horizontal placement</dd> 
<dt>YPlaDevice</dt> 
<dd>Device table for device specific adjustment of vertical placement</dd> 
<dt>XAdvDevice</dt> 
<dd>Device table for device specific adjustment of horizontal advance</dd> 
<dt>YAdDevice</dt> 
<dd>Device table for device specific adjustment of vertical advance</dd> 
<dt>XIdPlacement</dt> 
<dd>Horizontal placement metric id (for Multiple Master fonts - but that is all I know!)</dd> 
<dt>YIdPlacement</dt> 
<dd>Vertical placement metric id</dd> 
<dt>XIdAdvance</dt> 
<dd>Horizontal advance metric id</dd> 
<dt>YIdAdvance</dt> 
<dd>Vertical advance metric id</dd>
</dl> <h2>CORRESPONDANCE TO LAYOUT TYPES</h2>
<p>Here is what is stored in the ACTION_TYPE and MATCH_TYPE for each of the known GPOS subtable types:</p>

<pre>                1.1 1.2 2.1 2.2 3   4   5   6   7.1 7.2 7.3 8.1 8.2 8.3
  ACTION_TYPE    o   v   p   p  e   a   a   a    l   l   l   l   l   l
  MATCH_TYPE             g   c                   g   c   o   g   c   o
</pre> <h2>METHODS</h2> <h3>read_sub</h3>
<p>Reads the subtable into the data structures</p> <h3>$t-&gt;extension</h3>
<p>Returns the table type number for the extension table</p> <h3>$t-&gt;out_sub</h3>
<p>Outputs the subtable to the given filehandle</p> <h3>$t-&gt;read_value($format, $base, $lookup, $fh)</h3>
<p>Reads a value record from the current location in the file, according to the format given.</p> <h3>$t-&gt;read_delta($offset, $base, $lookup, $fh)</h3>
<p>Reads a delta (device table) at the given offset if it hasn not already been read. Store the offset and item in the lookup cache ($lookup-&gt;{' CACHE'})</p> <h3>$t-&gt;read_anchor($offset, $base, $lookup, $fh)</h3>
<p>Reads an Anchor table at the given offset if it has not already been read.</p> <h3>$t-&gt;fmt_value</h3>
<p>Returns the value format for a given value record</p> <h3>$t-&gt;out_value</h3>
<p>Returns the output string for the outputting of the value for a given format. Also updates the offset cache for any device tables referenced.</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
