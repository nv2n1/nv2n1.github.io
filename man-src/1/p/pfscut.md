---
title: "pfscut(1)"
name: "pfscut"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfscut/"
description: "pfscut – Extract a rectangle out of a frame in PFS stream"
---

<p>pfscut – Extract a rectangle out of a frame in PFS stream</p> <h2>SYNOPSIS</h2>
<pre><code>pfscut [--left &lt;columns&gt;] [--right &lt;columns&gt;] [--top &lt;rows&gt;] [--bottom &lt;rows&gt;] [--width &lt;new_width&gt;] [--height &lt;new_height&gt;] [--help] [x_ul y_ul x_br y_br]</code></pre><h2>DESCRIPTION</h2>
<p>Extract a rectangle out of each frame in PFS stream. You can either specify x and y coordinates of upper left and lower right corner (the coordinates start with 0 and rise in the left-to-right and up-to-botton directions) or give a combination of the options listed below.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--left &lt;columns&gt;, -l &lt;columns&gt;</dt> 
<dd>Number of columns to be cut out from the left edge of an image.</dd> 
<dt>--right &lt;columns&gt;, -r &lt;columns&gt;</dt> 
<dd>Number of columns to be cut out from the right edge of an image.</dd> 
<dt>--top &lt;rows&gt;, -t &lt;rows&gt;</dt> 
<dd>Number of rows to be cut out from the top edge of an image.</dd> 
<dt>--bottom &lt;rows&gt;, -b &lt;rows&gt;</dt> 
<dd>Number of rows to be cut out from the bottom edge of an image.</dd> 
<dt>--width &lt;new_width&gt;, -W &lt;new_width&gt;</dt> 
<dd>Width of an output image. Note that --width can be mixed with either --left or --right option.</dd> 
<dt>--height &lt;new_height&gt;, -H &lt;new_height&gt;</dt> 
<dd>Height of an output image. Note that --height can be mixed with either --top or --bottom option.</dd> 
<dt>--help, -h</dt> 
<dd>Print a list of commandline options.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin image.hdr | pfscut --left 20 --top 5 | pfsout out.hdr</dt> 
<dd>Cut out 20 columns from the left and 5 rows from the top edge of image.hdr and save frame as out.hdr.</dd> 
<dt>pfsin image.hdr | pfscut --left 20 --width 400 | pfsout out.hdr</dt> 
<dd>Cut out 20 columns from the left edge of image.hdr, and create output image 400 pixels in width.</dd> 
<dt>pfsin image.hdr | pfscut 0 0 511 511 | pfsout out.hdr</dt> 
<dd>Cut left-upper part of the image of the size 512x512 (note that coordinates start with 0 and 512 is the last row/column that is included in the resulting image).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1) <b>pfsout</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to Dorota Zdrojewska &lt;dzdrojewska@wi.ps.pl&gt;. 		</p>
