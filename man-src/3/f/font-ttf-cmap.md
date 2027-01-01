---
title: "Font::TTF::Cmap(3)"
name: "font-ttf-cmap"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-cmap/"
description: "Font::TTF::Cmap – Character map table"
---

<p>Font::TTF::Cmap – Character map table</p> <h2>DESCRIPTION</h2>
<p>Looks after the character map. For ease of use, the actual cmap is held in a hash against codepoint. Thus for a given table:</p>

<pre>    $gid = $font-&gt;{'cmap'}{'Tables'}[0]{'val'}{$code};
</pre>
<p>Note that $code should be a true value (0x1234) rather than a string representation.</p> <h2>INSTANCE VARIABLES</h2>
<p>The instance variables listed here are not preceded by a space due to their emulating structural information in the font.</p>
<dl> 
<dt>Num</dt> 
<dd>Number of subtables in this table</dd> 
<dt>Tables</dt> 
<dd>An array of subtables ([0..Num-1]) <p>Each subtable also has its own instance variables which are, again, not preceded by a space.</p> </dd>
</dl> <dl> 
<dt>Platform</dt> 
<dd>The platform number for this subtable</dd> 
<dt>Encoding</dt> 
<dd>The encoding number for this subtable</dd> 
<dt>Format</dt> 
<dd>Gives the stored format of this subtable</dd> 
<dt>Ver</dt> 
<dd>Gives the version (or language) information for this subtable</dd> 
<dt>val</dt> 
<dd>A hash keyed by the codepoint value (not a string) storing the glyph id</dd>
</dl> 
<p>The following cmap options are controlled by instance variables that start with a space:</p>
<dl> 
<dt>allowholes</dt> 
<dd>By default, when generating format 4 cmap subtables character codes that point to glyph zero (normally called .notdef) are not included in the subtable. In some cases including some of these character codes can result in a smaller format 4 subtable. To enable this behavior, set allowholes to non-zero.</dd>
</dl> <h2>METHODS</h2> <h3>$t-&gt;read</h3>
<p>Reads the cmap into memory. Format 4 subtables read the whole subtable and fill in the segmented array accordingly.</p> <h3>$t-&gt;ms_lookup($uni)</h3>
<p>Finds a Unicode table, giving preference to the MS one, and looks up the given Unicode codepoint in it to find the glyph id.</p> <h3>$t-&gt;find_ms</h3>
<p>Finds the a Unicode table, giving preference to the Microsoft one, and sets the &quot;mstable&quot; instance variable to it if found. Returns the table it finds.</p> <h3>$t-&gt;ms_enc</h3>
<p>Returns the encoding of the microsoft table (0 =&gt; symbol, etc.). Returns undef if there is no Microsoft cmap.</p> <h3>$t-&gt;out($fh)</h3>
<p>Writes out a cmap table to a filehandle. If it has not been read, then just copies from input file to output</p> <h3>$t-&gt;XML_element($context, $depth, $name, $val)</h3>
<p>Outputs the elements of the cmap in XML. We only need to process val here</p> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be in bytes. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h3>$t-&gt;update</h3>
<p>Tidies the cmap table.</p>
<p>Removes MS Fmt12 cmap if it is no longer needed.</p>
<p>Removes from all cmaps any codepoint that map to GID=0. Note that such entries will be re-introduced as necessary depending on the cmap format.</p> <h3>@map = $t-&gt;reverse(%opt)</h3>
<p>Returns a reverse map of the Unicode cmap. I.e. given a glyph gives the Unicode value for it. Options are:</p>
<dl> 
<dt>tnum</dt> 
<dd>Table number to use rather than the default Unicode table</dd> 
<dt>array</dt> 
<dd>Returns each element of reverse as an array since a glyph may be mapped by more than one Unicode value. The arrays are unsorted. Otherwise store any one unicode value for a glyph.</dd>
</dl> <h3>is_unicode($index)</h3>
<p>Returns whether the table of a given index is known to be a unicode table (as specified in the specifications)</p> <h2>BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>Format 14 (Unicode Variation Sequences) cmaps are not supported.</dd>
</dl> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
