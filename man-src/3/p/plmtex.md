---
title: "plmtex(3)"
name: "plmtex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plmtex/"
description: "plmtex – Write text relative to viewport boundaries"
---

<p><b>plmtex</b> - Write text relative to viewport boundaries</p> <h2>SYNOPSIS</h2>
<pre><code>plmtex(side, disp, pos, just, text)</code></pre><h2>DESCRIPTION</h2>
<p>Writes text at a specified position relative to the viewport boundaries. Text may be written inside or outside the viewport, but is clipped at the subpage boundaries. The reference point of a string lies along a line passing through the string at half the height of a capital letter. The position of the reference point along this line is determined by <i>just</i>, and the position of the reference point relative to the viewport is set by <i>disp</i> and <i>pos</i>.</p>
<p>Redacted form: General: <b>plmtex(side, disp, pos, just, text)</b></p>

<p>This function is used in examples 3, 4, 6-8, 11, 12, 14, 18, 23, and 26.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>side</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>An ascii character string specifying the side of the viewport along which the text is to be written. The string must be one of: b: Bottom of viewport, text written parallel to edge. bv: Bottom of viewport, text written at right angles to edge. l: Left of viewport, text written parallel to edge. lv: Left of viewport, text written at right angles to edge. r: Right of viewport, text written parallel to edge. rv: Right of viewport, text written at right angles to edge. t: Top of viewport, text written parallel to edge. tv: Top of viewport, text written at right angles to edge.  </dd> 
<dt><i>disp</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Position of the reference point of string, measured outwards from the specified viewport edge in units of the current character height. Use negative <i>disp</i> to write within the viewport.</dd> 
<dt><i>pos</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Position of the reference point of string along the specified edge, expressed as a fraction of the length of the edge.</dd> 
<dt><i>just</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Specifies the position of the string relative to its reference point. If <i>just</i>=0. , the reference point is at the left and if <i>just</i>=1. , it is at the right of the string. Other values of <i>just</i> give intermediate justifications.</dd> 
<dt><i>text</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>A UTF-8 character string to be written out.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
