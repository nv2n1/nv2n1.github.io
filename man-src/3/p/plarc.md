---
title: "plarc(3)"
name: "plarc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plarc/"
description: "plarc – Draw a circular or elliptical arc"
---

<p><b>plarc</b> - Draw a circular or elliptical arc</p> <h2>SYNOPSIS</h2>
<pre><code>plarc(x, y, a, b, angle1, angle2, rotate, fill)</code></pre><h2>DESCRIPTION</h2>
<p>Draw a possibly filled arc centered at <i>x</i>, <i>y</i> with semimajor axis <i>a</i> and semiminor axis <i>b</i>, starting at <i>angle1</i> and ending at <i>angle2</i>.</p>
<p>Redacted form: General: <b>plarc(x, y, a, b, angle1, angle2, rotate, fill)</b></p>

<p>This function is used in examples 3 and 27.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>x</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>X coordinate of arc center.</dd> 
<dt><i>y</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Y coordinate of arc center.</dd> 
<dt><i>a</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Length of the semimajor axis of the arc.</dd> 
<dt><i>b</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Length of the semiminor axis of the arc.</dd> 
<dt><i>angle1</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Starting angle of the arc relative to the semimajor axis.</dd> 
<dt><i>angle2</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Ending angle of the arc relative to the semimajor axis.</dd> 
<dt><i>rotate</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Angle of the semimajor axis relative to the X-axis.</dd> 
<dt><i>fill</i> (<b>PLBOOL</b>(3plplot), input)</dt> 
<dd>Draw a filled arc.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
