---
title: "PDF::Builder::Util(3)"
name: "pdf-builder-util"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-util/"
description: "PDF::Builder::Util – Utility package for often-used methods across the package"
---

<p>PDF::Builder::Util – Utility package for often-used methods across the package</p> <h3>PREDEFINED COLORS</h3>
<p>See the source of PDF::Builder::Resource::Colors for a complete list.</p>
<p><b>Please Note:</b> This is an amalgamation of the X11, SGML and (X)HTML specification sets.</p>
<p>There are many color model conversion and input conversion routines defined here.</p> <h3>STREAM FILTERS</h3>
<p>There are a number of functions here to handle stream filtering.</p> <h3>PREDEFINED GLYPH-NAMES</h3>
<p>See the file &quot;uniglyph.txt&quot; for a complete list.</p>
<p><b>Please Note:</b> You may notice that apart from the 'AGL/WGL4', names from the XML, (X)HTML and SGML specification sets have been included to enable interoperability towards PDF.</p>
<p>There are a number of functions here to handle various aspects of glyph identification.</p> <h3>PREDEFINED PAPER SIZES</h3>
<p>Dimensions are in points.</p>
<p><i>paper_size</i></p>

<pre>    @box_corners = paper_size($x1,$y1, $x2,$y2);
</pre>

<p>Returns an array ($x1,$y1, $x2,$y2) (full bounding box).</p>

<pre>    @box_corners = paper_size($x1,$y1);
</pre>

<p>Returns an array (0,0, $x1,$y1) (half bounding box).</p>

<pre>    @box_corners = paper_size($media_name);
</pre>

<p>Returns an array (0,0, paper_width,paper_height) for the named media.</p>

<pre>    @box_corners = paper_size($x1);
</pre>

<p>Returns an array (0,0, $x1,$x1) (single quadratic).</p><p>Otherwise, array (0,0, 612,792) (US Letter dimensions) is returned.</p> <p><i>getPaperSizes</i></p>

<pre>    %sizes = getPaperSizes();
</pre>

<p>Returns a hash containing the available paper size aliases as keys and their dimensions as a two-element array reference.</p><p>See the source of PDF::Builder::Resource::PaperSizes for the complete list.</p> <h3>STRING TO DIMENSION</h3>
<p>Convert a string &quot;number [unit]&quot; to the value in desired units. Units are case-insensitive (the input is first folded to lower case).</p>
<p>Supported units: mm, cm, in (inch), pt (Big point, 72/inch), ppt (printer's point, 72.27/inch), pc (pica, 6/inch), dd (Didot point, 67.5532/inch), and cc (Ciceros, 5.62943/inch). More can be added easily. Invalid units are a fatal error.</p>
<p><i>str2dim</i></p>

<pre>    $value = str2dim($string, $type, $default_units);
</pre>

<p>$string contains a number and optionally, a unit. Space(s) between the number and the unit are optional. E.g., '200', '35.2 mm', and '1.5in' are all allowable input strings.</p><p>$type is for validation of the input $string's numeric value. The first character is <b>i</b> for an <i>integer</i> is required (no decimal point), or <b>f</b> for other (floating point) numbers. Next is an optional <b>c</b> to indicate that an out-of-range input value is to be silently <i>clamped</i> to be within the given range (the default is to raise a fatal error). Finally, an optional <i>range</i> expression: {lower limit,upper limit}. The limits are either numbers or <b>*</b> (to indicate +/- infinity (no limit) on that end of the range). <b>{</b> is <b>[</b> to say that the lower limit is <i>included</i> in the range, while <b>(</b> says that the lower limit is <i>excluded</i> from the range. Likewise, <b>}</b> is <b>]</b> for <i>included</i> upper limit, and <b>)</b> for <i>excluded</i>. The limits (and silent clamping, or fatal error if the input is out of range) are against the input value, before conversion to the output units.</p>
<p>Example types:</p>
<dl> 
<dt>'f(*,*)' no limits (the default) -- all values OK</dt> 
 
<dt>'i(0,*)' integer greater than 0</dt> 
 
<dt>'fc[-3.2,7.86]' a number between -3.2 and 7.86, with value clamped to be within that range (including the endpoints)</dt> 

</dl> <p>$default_units is a required string, giving the units that the input is converted to. For example, if the default units are 'pt', and the input string '2 in', the output value would be '144'. If the input string has no explicit units, it is assumed to be in the default units (no conversion is done).</p>
