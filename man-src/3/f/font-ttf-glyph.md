---
title: "Font::TTF::Glyph(3)"
name: "font-ttf-glyph"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-glyph/"
description: "Font::TTF::Glyph – Holds a information for a single glyph"
---

<p>Font::TTF::Glyph – Holds a information for a single glyph</p> <h2>DESCRIPTION</h2>
<p>This is a single glyph description as held in a TT font. On creation only its header is read. Thus you can get the bounding box of each glyph without having to read all the other information.</p> <h2>INSTANCE VARIABLES</h2>
<p>In addition to the named variables in a glyph header (&quot;xMin&quot; etc.), there are also all capital instance variables for holding working information, mostly from the location table.</p> <h3>Variables for all glyphs:</h3>
<p>The standard attributes each glyph has are:</p>
<dl> 
<dt>numberOfContours</dt> 
<dd>For simple glyphs this will be the count of contours. For compound glyphs this will be -1.</dd> 
<dt>xMin</dt> 
 
<dt>yMin</dt> 
 
<dt>xMax</dt> 
 
<dt>yMax</dt> 
<dd>These identify the bounding box of the glyph.</dd>
</dl>
<p>There are also other, derived, instance variables for each glyph which are read when the whole glyph is read (via &quot;read_dat&quot;):</p>
<dl> 
<dt>instLen</dt> 
<dd>Number of bytes in the hinting instructions (Warning this variable is deprecated, use &quot;length($g-&quot;{'hints'})&gt; instead).</dd> 
<dt>hints</dt> 
<dd>The string containing the hinting code for the glyph</dd>
</dl> <h3>Variables for simple glyphs (numberOfContours &gt;= 0):</h3>
<dl> 
<dt>endPoints</dt> 
<dd>An array of endpoints for each contour in the glyph. There are &quot;numberOfContours&quot; contours in a glyph. The number of points in a glyph is equal to the highest endpoint of a contour.</dd> 
<dt>numPoints</dt> 
<dd>This is a generated value which contains the total number of points for this simple glyph.</dd>
</dl>
<p>There are also a number of arrays indexed by point number:</p>
<dl> 
<dt>flags</dt> 
<dd>The flags associated with reading this point. The flags for a point are recalculated for a point when it is &quot;update&quot;d. Thus the flags are not very useful. The only important bit is bit 0 which indicates whether the point is an 'on' curve point, or an 'off' curve point.</dd> 
<dt>x</dt> 
<dd>The absolute x co-ordinate of the point.</dd> 
<dt>y</dt> 
<dd>The absolute y co-ordinate of the point</dd>
</dl> <h3>Variables for compound glyphs (numberOfContours == -1):</h3>
<dl> 
<dt>metric</dt> 
<dd>This holds the component number (not its glyph number) of the component from which the metrics for this glyph should be taken.</dd> 
<dt>comps</dt> 
<dd>This is an array of hashes for each component. Each hash has a number of elements:</dd>
</dl> <dl> 
<dt>glyph</dt> 
<dd>The glyph number of the glyph which comprises this component of the composite. NOTE: In some badly generated fonts, &quot;glyph&quot; may contain a numerical value but that glyph might not actually exist in the font file. This could occur in any glyph, but is particularly likely for glyphs that have no strokes, such as SPACE, U+00A0 NO-BREAK SPACE, or U+200B ZERO WIDTH SPACE.</dd> 
<dt>args</dt> 
<dd>An array of two arguments which may be an x, y co-ordinate or two attachment points (one on the base glyph the other on the component). See flags for details.</dd> 
<dt>flag</dt> 
<dd>The flag for this component</dd> 
<dt>scale</dt> 
<dd>A 4 number array for component scaling. This allows stretching, rotating, etc. Note that scaling applies to placement co-ordinates (rather than attachment points) before locating rather than after.</dd>
</dl> 
<dl> 
<dt>numPoints</dt> 
<dd>This is a generated value which contains the number of components read in for this compound glyph.</dd>
</dl> <h3>Private instance variables:</h3>
<dl> 
<dt>INFILE (P)</dt> 
<dd>The input file form which to read any information</dd> 
<dt>LOC (P)</dt> 
<dd>Location relative to the start of the glyf table in the read file</dd> 
<dt>BASE (P)</dt> 
<dd>The location of the glyf table in the read file</dd> 
<dt>LEN (P)</dt> 
<dd>This is the number of bytes required by the glyph. It should be kept up to date by calling the &quot;update&quot; method whenever any of the glyph content changes.</dd> 
<dt>OUTLOC (P)</dt> 
<dd>Location relative to the start of the glyf table. This variable is only active whilst the output process is going on. It is used to inform the location table where the glyph is located, since the glyf table is output before the loca table due to alphabetical ordering.</dd> 
<dt>OUTLEN (P)</dt> 
<dd>This indicates the length of the glyph data when it is output. This more accurately reflects the internal memory form than the &quot;LEN&quot; variable which only reflects the read file length. The &quot;OUTLEN&quot; variable is only set after calling &quot;out&quot; or &quot;out_dat&quot;.</dd>
</dl> <h3>Editing</h3>
<p>If you want to edit a glyph in some way, then you should read_dat the glyph, then make your changes and then update the glyph or set the $g-&gt;{' isDirty'} variable. The application must ensure that the following instance variables are correct, from which update will calculate the rest, including the bounding box information.</p>

<pre>    numPoints
    numberOfContours
    endPoints
    x, y, flags         (only flags bit 0)
    instLen
    hints
</pre>
<p>For components, the numPoints, x, y, endPoints &amp; flags are not required but the following information is required for each component.</p>

<pre>    flag                (bits 2, 10, 11, 12)
    glyph
    args
    scale
    metric              (glyph instance variable)
</pre>  <h2>Font::TTF::Glyph-&gt;new(%parms)</h2>
<p>Creates a new glyph setting various instance variables</p> <h3>$g-&gt;read</h3>
<p>Reads the header component of the glyph (numberOfContours and bounding box) and also the glyph content, but into a data field rather than breaking it down into its constituent structures. Use read_dat for this.</p> <h3>$g-&gt;read_dat</h3>
<p>Reads the contents of the glyph (components and curves, etc.) from the memory store &quot;DAT&quot; into structures within the object.</p> <h3>$g-&gt;out($fh)</h3>
<p>Writes the glyph data to outfile</p> <h3>$g-&gt;out_xml($context, $depth)</h3>
<p>Outputs an XML description of the glyph</p> <h3>$g-&gt;dirty($val)</h3>
<p>This sets the dirty flag to the given value or 1 if no given value. It returns the value of the flag</p> <h3>$g-&gt;update</h3>
<p>Generates a &quot;$self-&quot;{'DAT'}&gt; from the internal structures, if the data has been read into structures in the first place. If you are building a glyph from scratch you will need to set the instance variable ' isDirty'.</p> <h3>$g-&gt;update_bbox</h3>
<p>Updates the bounding box for this glyph according to the points in the glyph</p> <h3>$g-&gt;maxInfo</h3>
<p>Returns lots of information about a glyph so that the &quot;maxp&quot; table can update itself. Returns array containing contributions of this glyph to maxPoints, maxContours, maxCompositePoints, maxCompositeContours, maxSizeOfInstructions, maxComponentElements, and maxComponentDepth.</p> <h3>$g-&gt;empty</h3>
<p>Empties the glyph of all information to the level of not having been read. Useful for saving memory in apps with many glyphs being read</p> <h3>$g-&gt;get_points</h3>
<p>This method creates point information for a compound glyph. The information is stored in the same place as if the glyph was not a compound, but since numberOfContours is negative, the glyph is still marked as being a compound</p> <h3>$g-&gt;get_refs</h3>
<p>Returns an array of all the glyph ids that are used to make up this glyph. That is all the compounds and their references and so on. If this glyph is not a compound, then returns an empty array.</p>
<p>Please note the warning about bad fonts that reference nonexistent glyphs under INSTANCE VARIABLES above. This function will not attempt to filter out nonexistent glyph numbers.</p> <h2>BUGS</h2>
<ul> <li>The instance variables used here are somewhat clunky and inconsistent with the other tables.</li> <li>&quot;update&quot; doesn't re-calculate the bounding box or &quot;numberOfContours&quot;.</li>
</ul> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
