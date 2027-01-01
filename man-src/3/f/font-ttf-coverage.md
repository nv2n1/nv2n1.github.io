---
title: "Font::TTF::Coverage(3)"
name: "font-ttf-coverage"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-coverage/"
description: "Font::TTF::Coverage – Opentype coverage and class definition objects"
---

<p>Font::TTF::Coverage – Opentype coverage and class definition objects</p> <h2>DESCRIPTION</h2>
<p>Coverage tables and class definition objects are virtually identical concepts in OpenType. Their difference comes purely in their storage. Therefore we can say that a coverage table is a class definition in which the class definition for each glyph is the corresponding index in the coverage table. The resulting data structure is that a Coverage table has the following fields:</p>
<dl> 
<dt>cover</dt> 
<dd>A boolean to indicate whether this table is a coverage table (TRUE) or a class definition (FALSE)</dd> 
<dt>val</dt> 
<dd>A hash of glyph ids against values (either coverage index or class value)</dd> 
<dt>fmt</dt> 
<dd>The storage format used is given here, but is recalculated when the table is written out.</dd> 
<dt>count</dt> 
<dd>A count of the elements in a coverage table for use with add. Each subsequent addition is added with the current count and increments the count.</dd> 
<dt>max</dt> 
<dd>Maximum class value in a class table.</dd>
</dl> <h2>METHODS</h2> <h3>new($isCover [, vals])</h3>
<p>Creates a new coverage table or class definition table, depending upon the value of $isCover. if $isCover then vals may be a list of glyphs to include in order. If no $isCover, then vals is a hash of glyphs against class values.</p> <h3>read($fh)</h3>
<p>Reads the coverage/class table from the given file handle</p> <h3>out($fh, $state)</h3>
<p>Writes the coverage/class table to the given file handle. If $state is 1 then the output string is returned rather than being output to a filehandle.</p> <h3>$c-&gt;add($glyphid[, $class])</h3>
<p>Adds a glyph id to the coverage or class table. Returns the index or class number of the glyphid added.</p> <h3>$c-&gt;signature</h3>
<p>Returns a vector of all the glyph ids covered by this coverage table or class</p> <h3>@map=$c-&gt;sort</h3>
<p>Sorts the coverage table so that indexes are in ascending order of glyphid. Returns a map such that $map[$new_index]=$old_index.</p> <h3>$c-&gt;out_xml($context)</h3>
<p>Outputs this coverage/class in XML</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
