---
title: "Font::AFM(3)"
name: "font-afm"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-afm/"
description: "Font::AFM – Interface to Adobe Font Metrics files"
---

<p>Font::AFM – Interface to Adobe Font Metrics files</p> <h2>SYNOPSIS</h2>
<pre><code> use Font::AFM;
 $h = new Font::AFM "Helvetica";
 $copyright = $h-&gt;Notice;
 $w = $h-&gt;Wx-&gt;{"aring"};
 $w = $h-&gt;stringwidth("Gisle", 10);
 $h-&gt;dump;  # for debugging</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the Font::AFM class. Objects of this class are initialised from an AFM (Adobe Font Metrics) file and allow you to obtain information about the font and the metrics of the various glyphs in the font.</p>
<p>All measurements in AFM files are given in terms of units equal to 1/1000 of the scale factor of the font being used. To compute actual sizes in a document, these amounts should be multiplied by (scale factor of font)/1000.</p>
<p>The following methods are available:</p>
<dl> 
<dt>$afm = Font::AFM-&gt;new($fontname)</dt> 
<dd>Object constructor. Takes the name of the font as argument. Croaks if the font can not be found.</dd> 
<dt>$afm-&gt;<b>latin1_wx_table()</b></dt> 
<dd>Returns a 256-element array, where each element contains the width of the corresponding character in the iso-8859-1 character set.</dd> 
<dt>$afm-&gt;stringwidth($string, [$fontsize])</dt> 
<dd>Returns the width of the argument string. The string is assumed to be encoded in the iso-8859-1 character set. A second argument can be used to scale the width according to the font size.</dd> 
<dt>$afm-&gt;FontName</dt> 
<dd>The name of the font as presented to the PostScript language &quot;findfont&quot; operator, for instance &quot;Times-Roman&quot;.</dd> 
<dt>$afm-&gt;FullName</dt> 
<dd>Unique, human-readable name for an individual font, for instance &quot;Times Roman&quot;.</dd> 
<dt>$afm-&gt;FamilyName</dt> 
<dd>Human-readable name for a group of fonts that are stylistic variants of a single design. All fonts that are members of such a group should have exactly the same &quot;FamilyName&quot;. Example of a family name is &quot;Times&quot;.</dd> 
<dt>$afm-&gt;Weight</dt> 
<dd>Human-readable name for the weight, or &quot;boldness&quot;, attribute of a font. Examples are &quot;Roman&quot;, &quot;Bold&quot;, &quot;Light&quot;.</dd> 
<dt>$afm-&gt;ItalicAngle</dt> 
<dd>Angle in degrees counterclockwise from the vertical of the dominant vertical strokes of the font.</dd> 
<dt>$afm-&gt;IsFixedPitch</dt> 
<dd>If &quot;true&quot;, the font is a fixed-pitch (monospaced) font.</dd> 
<dt>$afm-&gt;FontBBox</dt> 
<dd>A string of four numbers giving the lower-left x, lower-left y, upper-right x, and upper-right y of the font bounding box. The font bounding box is the smallest rectangle enclosing the shape that would result if all the characters of the font were placed with their origins coincident, and then painted.</dd> 
<dt>$afm-&gt;UnderlinePosition</dt> 
<dd>Recommended distance from the baseline for positioning underline strokes. This number is the y coordinate of the center of the stroke.</dd> 
<dt>$afm-&gt;UnderlineThickness</dt> 
<dd>Recommended stroke width for underlining.</dd> 
<dt>$afm-&gt;Version</dt> 
<dd>Version number of the font.</dd> 
<dt>$afm-&gt;Notice</dt> 
<dd>Trademark or copyright notice, if applicable.</dd> 
<dt>$afm-&gt;Comment</dt> 
<dd>Comments found in the AFM file.</dd> 
<dt>$afm-&gt;EncodingScheme</dt> 
<dd>The name of the standard encoding scheme for the font. Most Adobe fonts use the &quot;AdobeStandardEncoding&quot;. Special fonts might state &quot;FontSpecific&quot;.</dd> 
<dt>$afm-&gt;CapHeight</dt> 
<dd>Usually the y-value of the top of the capital H.</dd> 
<dt>$afm-&gt;XHeight</dt> 
<dd>Typically the y-value of the top of the lowercase x.</dd> 
<dt>$afm-&gt;Ascender</dt> 
<dd>Typically the y-value of the top of the lowercase d.</dd> 
<dt>$afm-&gt;Descender</dt> 
<dd>Typically the y-value of the bottom of the lowercase p.</dd> 
<dt>$afm-&gt;Wx</dt> 
<dd>Returns a hash table that maps from glyph names to the width of that glyph.</dd> 
<dt>$afm-&gt;BBox</dt> 
<dd>Returns a hash table that maps from glyph names to bounding box information. The bounding box consist of four numbers: llx, lly, urx, ury.</dd> 
<dt>$afm-&gt;dump</dt> 
<dd>Dumps the content of the Font::AFM object to STDOUT. Might sometimes be useful for debugging.</dd>
</dl>
<p>The AFM specification can be found at:</p>

<pre>   http://partners.adobe.com/asn/developer/pdfs/tn/5004.AFM_Spec.pdf
</pre> <h2>ENVIRONMENT</h2>
<dl> 
<dt>METRICS</dt> 
<dd>Contains the path to search for AFM-files. Format is as for the PATH environment variable. The default path built into this library is:  <pre> /usr/lib/afm:/usr/local/lib/afm:/usr/openwin/lib/fonts/afm/:.
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>Kerning data and composite character data are not yet parsed. Ligature data is not parsed.</p> <h2>COPYRIGHT</h2>
<p>Copyright 1995-1998 Gisle Aas. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
