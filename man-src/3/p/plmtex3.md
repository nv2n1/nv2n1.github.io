---
title: "plmtex3(3)"
name: "plmtex3"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plmtex3/"
description: "plmtex3 – Write text relative to viewport boundaries in 3D plots"
---

<p><b>plmtex3</b> - Write text relative to viewport boundaries in 3D plots</p> <h2>SYNOPSIS</h2>
<pre><code>plmtex3(side, disp, pos, just, text)</code></pre><h2>DESCRIPTION</h2>
<p>Writes text at a specified position relative to the viewport boundaries. Text may be written inside or outside the viewport, but is clipped at the subpage boundaries. The reference point of a string lies along a line passing through the string at half the height of a capital letter. The position of the reference point along this line is determined by <i>just</i>, and the position of the reference point relative to the viewport is set by <i>disp</i> and <i>pos</i>.</p>
<p>Redacted form: <b>plmtex3(side, disp, pos, just, text)</b></p>
<p>This function is used in example 28.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>side</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>An ascii character string specifying the side of the viewport along which the text is to be written. The string should contain one or more of the following characters: [xyz][ps][v]. Only one label is drawn at a time, i.e. xyp will only label the X axis, not both the X and Y axes. x: Label the X axis. y: Label the Y axis. z: Label the Z axis. p: Label the primary axis. For Z this is the leftmost Z axis. For X it is the axis that starts at y-min. For Y it is the axis that starts at x-min. s: Label the secondary axis. v: Draw the text perpendicular to the axis.  </dd> 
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
