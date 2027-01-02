---
title: "pfspad(1)"
name: "pfspad"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfspad/"
description: "pfspad – Add borders to a frame in PFS stream"
---

<p>pfspad – Add borders to a frame in PFS stream</p> <h2>SYNOPSIS</h2>
<pre><code>pfspad [--left &lt;columns&gt;] [--right &lt;columns&gt;] [--top &lt;rows&gt;] [--bottom &lt;rows&gt;] [--width &lt;new_width&gt;] [--height &lt;new_height&gt;] [--R &lt;val&gt;] [--G &lt;val&gt;] [--B &lt;val&gt;] [--Y &lt;val&gt;] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>Add borders to each frame in PFS stream. User specifies size of left, right, top and bottom border or size of an output image. Color of borders can be specified as well.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--left &lt;columns&gt;, -l &lt;columns&gt;</dt> 
<dd>Width in pixels of the left border.</dd> 
<dt>--right &lt;columns&gt;, -r &lt;columns&gt;</dt> 
<dd>Width in pixels of the right border.</dd> 
<dt>--top &lt;rows&gt;, -t &lt;rows&gt;</dt> 
<dd>Height in pixels of the top border.</dd> 
<dt>--bottom &lt;rows&gt;, -b &lt;rows&gt;</dt> 
<dd>Height in pixels of the bottom border.</dd> 
<dt>--width &lt;new_width&gt;, -W &lt;new_width&gt;</dt> 
<dd>Width of an output image. Note that --width can be mixed with either --left or --right option.</dd> 
<dt>--height &lt;new_height&gt;, -H &lt;new_height&gt;</dt> 
<dd>Height of an output image. Note that --height can be mixed with either --top or --bottom option.</dd> 
<dt>--R &lt;val&gt;, -R &lt;val&gt;, --G &lt;val&gt;, -G &lt;val&gt;, --B &lt;val&gt;, -B &lt;val&gt;</dt> 
<dd>Color of borders in RGB mode. Default color is black, and if some of the components is not specified, its value is set to 0.0.</dd> 
<dt>--Y &lt;val&gt;, -Y &lt;val&gt;</dt> 
<dd>Color of borders in luminance mode.</dd> 
<dt>--help, -h</dt> 
<dd>Print a list of commandline options.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin image.hdr | pfspad --left 50 --bottom 20 | pfsout out.hdr</dt> 
<dd>Add 50 columns to the left and 20 rows to the bottom side of image.hdr. Color of borders is default black.</dd> 
<dt>pfsin image.hdr | pfspad --top 20 --height 500 --width 400 --R 1.0 | pfsout out.hdr</dt> 
<dd>Add 20 rows to the top side of image.hdr and create output image out.hdr 500 pixels in height and 400 pixels in width. Color of borders is set to red.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1) <b>pfsout</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to Dorota Zdrojewska &lt;dzdrojewska@wi.ps.pl&gt;. 		</p>
