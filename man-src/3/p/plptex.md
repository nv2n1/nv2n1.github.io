---
title: "plptex(3)"
name: "plptex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plptex/"
description: "plptex – Write text inside the viewport"
---

<p><b>plptex</b> - Write text inside the viewport</p> <h2>SYNOPSIS</h2>
<pre><code>plptex(x, y, dx, dy, just, text)</code></pre><h2>DESCRIPTION</h2>
<p>Writes text at a specified position and inclination within the viewport. Text is clipped at the viewport boundaries. The reference point of a string lies along a line passing through the string at half the height of a capital letter. The position of the reference point along this line is determined by <i>just</i>, the reference point is placed at world coordinates (<i>x</i>, <i>y</i>) within the viewport. The inclination of the string is specified in terms of differences of world coordinates making it easy to write text parallel to a line in a graph.</p>
<p>Redacted form: <b>plptex(x, y, dx, dy, just, text)</b></p>
<p>This function is used in example 2-4,10,12-14,20,23,24,26.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>x</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>x coordinate of reference point of string.</dd> 
<dt><i>y</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>y coordinate of reference point of string.</dd> 
<dt><i>dx</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Together with <i>dy</i>, this specifies the inclination of the string. The baseline of the string is parallel to a line joining (<i>x</i>, <i>y</i>) to (<i>x</i>+<i>dx</i>, <i>y</i>+<i>dy</i>) .</dd> 
<dt><i>dy</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Together with <i>dx</i>, this specifies the inclination of the string.</dd> 
<dt><i>just</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Specifies the position of the string relative to its reference point. If <i>just</i>=0. , the reference point is at the left and if <i>just</i>=1. , it is at the right of the string. Other values of <i>just</i> give intermediate justifications.</dd> 
<dt><i>text</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>A UTF-8 character string to be written out.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
