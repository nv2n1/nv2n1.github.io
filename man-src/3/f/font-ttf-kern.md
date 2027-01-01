---
title: "Font::TTF::Kern(3)"
name: "font-ttf-kern"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-kern/"
description: "Font::TTF::Kern – Kerning tables"
---

<p>Font::TTF::Kern – Kerning tables</p> <h2>DESCRIPTION</h2>
<p>Kerning tables are held as an ordered collection of subtables each giving incremental information regarding the kerning of various pairs of glyphs.</p>
<p>The basic structure of the kerning data structure is:</p>

<pre>    $kern = $f-&gt;{'kern'}{'tables'}[$tnum]{'kerns'}{$leftnum}{$rightnum};
</pre>
<p>Due to the possible complexity of some kerning tables the above information is insufficient. Reference also needs to be made to the type of the table and the coverage field.</p> <h2>INSTANCE VARIABLES</h2>
<p>The instance variables for a kerning table are relatively straightforward.</p>
<dl> 
<dt>Version</dt> 
<dd>Version number of the kerning table</dd> 
<dt>Num</dt> 
<dd>Number of subtables in the kerning table</dd> 
<dt>tables</dt> 
<dd>Array of subtables in the kerning table <p>Each subtable has a number of instance variables.</p> </dd>
</dl> <dl> 
<dt>kern</dt> 
<dd>A two level hash array containing kerning values. The indexing is left is via left class and right class. It may seem using hashes is strange, but most tables are not type 2 and this method saves empty array values.</dd> 
<dt>type</dt> 
<dd>Stores the table type. Only type 0 and type 2 tables are specified for TrueType so far.</dd> 
<dt>coverage</dt> 
<dd>A bit field of coverage information regarding the kerning value. See the TrueType specification for details.</dd> 
<dt>Version</dt> 
<dd>Contains the version number of the table.</dd> 
<dt>Num</dt> 
<dd>Number of kerning pairs in this type 0 table.</dd> 
<dt>left</dt> 
<dd>An array indexed by glyph - left_first which returns a class number for the glyph in type 2 tables.</dd> 
<dt>right</dt> 
<dd>An array indexed by glyph - right_first which returns a class number for the glyph in type 2 tables.</dd> 
<dt>left_first</dt> 
<dd>the glyph number of the first element in the left array for type 2 tables.</dd> 
<dt>right_first</dt> 
<dd>the glyph number of the first element in the right array for type 2 tables.</dd> 
<dt>num_left</dt> 
<dd>Number of left classes</dd> 
<dt>num_right</dt> 
<dd>Number of right classes</dd>
</dl>  <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the whole kerning table into structures</p> <h3>$t-&gt;out($fh)</h3>
<p>Outputs the kerning tables to the given file</p> <h3>$t-&gt;XML_element($context, $depth, $key, $value)</h3>
<p>Handles outputting the kern hash into XML a little more tidily</p> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h2>BUGS</h2>
<ul> <li>Only supports kerning table types 0 &amp; 2.</li> <li>No real support functions to <i>do</i> anything with the kerning tables yet.</li>
</ul> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
