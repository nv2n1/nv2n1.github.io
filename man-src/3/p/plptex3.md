---
title: "plptex3(3)"
name: "plptex3"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plptex3/"
description: "plptex3 – Write text inside the viewport of a 3D plot"
---

<p><b>plptex3</b> - Write text inside the viewport of a 3D plot</p> <h2>SYNOPSIS</h2>
<pre><code>plptex3(wx, wy, wz, dx, dy, dz, sx, sy, sz, just, text)</code></pre><h2>DESCRIPTION</h2>
<p>Writes text at a specified position and inclination and with a specified shear within the viewport. Text is clipped at the viewport boundaries. The reference point of a string lies along a line passing through the string at half the height of a capital letter. The position of the reference point along this line is determined by <i>just</i>, and the reference point is placed at world coordinates (<i>wx</i>, <i>wy</i>, <i>wz</i>) within the viewport. The inclination and shear of the string is specified in terms of differences of world coordinates making it easy to write text parallel to a line in a graph.</p>
<p>Redacted form: <b>plptex3(x, y, z, dx, dy, dz, sx, sy, sz, just, text) </b></p>
<p>This function is used in example 28.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>wx</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>x world coordinate of reference point of string.</dd> 
<dt><i>wy</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>y world coordinate of reference point of string.</dd> 
<dt><i>wz</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>z world coordinate of reference point of string.</dd> 
<dt><i>dx</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Together with <i>dy</i> and <i>dz </i>, this specifies the inclination of the string. The baseline of the string is parallel to a line joining (<i>x</i>, <i>y</i>, <i>z</i>) to (<i>x</i>+<i>dx</i>, <i>y</i>+<i>dy</i>, <i>z</i>+<i>dz</i>) .</dd> 
<dt><i>dy</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Together with <i>dx</i> and <i>dz</i>, this specifies the inclination of the string.</dd> 
<dt><i>dz</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Together with <i>dx</i> and <i>dy</i>, this specifies the inclination of the string.</dd> 
<dt><i>sx</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Together with <i>sy</i> and <i>sz </i>, this specifies the shear of the string. The string is sheared so that the characters are vertically parallel to a line joining (<i>x</i>, <i>y</i>, <i>z</i>) to (<i>x</i>+<i>sx</i>, <i>y</i>+<i>sy</i>, <i>z</i>+<i>sz</i>) . If <i>sx</i> = <i>sy</i> = <i>sz</i> = 0.) then the text is not sheared.</dd> 
<dt><i>sy</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Together with <i>sx</i> and <i>sz</i>, this specifies shear of the string.</dd> 
<dt><i>sz</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Together with <i>sx</i> and <i>sy</i>, this specifies shear of the string.</dd> 
<dt><i>just</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Specifies the position of the string relative to its reference point. If <i>just</i>=0. , the reference point is at the left and if <i>just</i>=1. , it is at the right of the string. Other values of <i>just</i> give intermediate justifications.</dd> 
<dt><i>text</i> (<b>PLCHAR_VECTOR</b>(3plplot), input)</dt> 
<dd>A UTF-8 character string to be written out.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
