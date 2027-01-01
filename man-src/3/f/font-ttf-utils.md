---
title: "Font::TTF::Utils(3)"
name: "font-ttf-utils"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-utils/"
description: "Font::TTF::Utils – Utility functions to save fingers"
---

<p>Font::TTF::Utils – Utility functions to save fingers</p> <h2>DESCRIPTION</h2>
<p>Lots of useful functions to save my fingers, especially for trivial tables</p> <h2>FUNCTIONS</h2>
<p>The following functions are exported</p> <h3>($val, $pos) = TTF_Init_Fields ($str, $pos)</h3>
<p>Given a field description from the &quot;DATA&quot; section, creates an absolute entry in the fields associative array for the class</p> <h3>TTF_Read_Fields($obj, $dat, $fields)</h3>
<p>Given a block of data large enough to account for all the fields in a table, processes the data block to convert to the values in the objects instance variables by name based on the list in the &quot;DATA&quot; block which has been run through &quot;TTF_Init_Fields&quot;</p> <h3>TTF_Unpack($fmt, $dat)</h3>
<p>A TrueType types equivalent of Perls &quot;unpack&quot; function. Thus $fmt consists of type followed by an optional number of elements to read including *. The type may be one of:</p>

<pre>    c       BYTE
    C       CHAR
    f       FIXED
    F       F2DOT14
    l       LONG
    L       ULONG
    s       SHORT
    S       USHORT
    v       Version number (FIXED)
</pre>
<p>Note that &quot;FUNIT&quot;, &quot;FWORD&quot; and &quot;UFWORD&quot; are not data types but units.</p>
<p>Returns array of scalar (first element) depending on context</p> <h3>$dat = TTF_Out_Fields($obj, $fields, $len)</h3>
<p>Given the fields table from &quot;TTF_Init_Fields&quot; writes out the instance variables from the object to the filehandle in TTF binary form.</p> <h3>$dat = TTF_Pack($fmt, @data)</h3>
<p>The TrueType equivalent to Perl's &quot;pack&quot; function. See details of &quot;TTF_Unpack&quot; for how to work the $fmt string.</p> <h3>($num, $range, $select, $shift) = TTF_bininfo($num)</h3>
<p>Calculates binary search information from a number of elements</p> <h3>TTF_word_utf8($str)</h3>
<p>Returns the UTF8 form of the 16 bit string, assumed to be in big endian order, including surrogate handling</p> <h3>TTF_utf8_word($str)</h3>
<p>Returns the 16-bit form in big endian order of the UTF 8 string, including surrogate handling to Unicode.</p> <h3>XML_hexdump($context, $dat)</h3>
<p>Dumps out the given data as a sequence of &lt;data&gt; blocks each 16 bytes wide</p> <h3>XML_outhints</h3>
<p>Converts a binary string of hinting code into a textual representation</p> <h3>make_circle($f, $cmap, [$dia, $sb, $opts])</h3>
<p>Adds a dotted circle to a font. This function is very configurable. The parameters passed in are:</p>
<dl> 
<dt>$f</dt> 
<dd>Font to work with. This is required.</dd> 
<dt>$cmap</dt> 
<dd>A cmap table (not the 'val' sub-element of a cmap) to add the glyph too. Optional.</dd> 
<dt>$dia</dt> 
<dd>Optional diameter for the main circle. Defaults to 80% em</dd> 
<dt>$sb</dt> 
<dd>Side bearing. The left and right side-bearings are always the same. This value defaults to 10% em.</dd>
</dl>
<p>There are various options to control all sorts of interesting aspects of the circle</p>
<dl> 
<dt>numDots</dt> 
<dd>Number of dots in the circle</dd> 
<dt>numPoints</dt> 
<dd>Number of curve points to use to create each dot</dd> 
<dt>uid</dt> 
<dd>Unicode reference to store this glyph under in the cmap. Defaults to 0x25CC</dd> 
<dt>pname</dt> 
<dd>Postscript name to give the glyph. Defaults to uni25CC.</dd> 
<dt>-dRadius</dt> 
<dd>Radius of each dot.</dd>
</dl> <h2>BUGS</h2>
<p>No known bugs</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
