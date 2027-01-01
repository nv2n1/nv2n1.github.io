---
title: "plcol0(3)"
name: "plcol0"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plcol0/"
description: "plcol0 – Set color, cmap0"
---

<p><b>plcol0</b> - Set color, cmap0</p> <h2>SYNOPSIS</h2>
<pre><code>plcol0(icol0)</code></pre><h2>DESCRIPTION</h2>
<p>Sets the color index for cmap0 (see the PLplot documentation).</p>
<p>Redacted form: <b>plcol0(icol0)</b></p>
<p>This function is used in examples 1-9, 11-16, 18-27, and 29.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>icol0</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Integer representing the color. The defaults at present are (these may change):</dd>
</dl> 
<p>0 black (default background)</p>
<p>1 red (default foreground)</p>
<p>2 yellow</p>
<p>3 green</p>
<p>4 aquamarine</p>
<p>5 pink</p>
<p>6 wheat</p>
<p>7 grey</p>
<p>8 brown</p>
<p>9 blue</p>
<p>10 BlueViolet</p>
<p>11 cyan</p>
<p>12 turquoise</p>
<p>13 magenta</p>
<p>14 salmon</p>
<p>15 white</p>
<p> <br/> Use <b>plscmap0</b>(3plplot) to change the entire cmap0 color palette and <b>plscol0</b>(3plplot) to change an individual color in the cmap0 color palette.</p>
 <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>
