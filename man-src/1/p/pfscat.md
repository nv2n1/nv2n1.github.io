---
title: "pfscat(1)"
name: "pfscat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfscat/"
description: "pfscat – Concatenate frames in PFS stream"
---

<p>pfscat – Concatenate frames in PFS stream</p> <h2>SYNOPSIS</h2>
<pre><code>pfscat [--horizontal] [--vertical] [-j &lt;type&gt;] [-R &lt;val&gt;] [-G &lt;val&gt;] [-B &lt;val&gt;] [-Y &lt;val&gt;] [--help] image1.pfs image2.pfs ...</code></pre><h2>DESCRIPTION</h2>
<p>Read number of frames as input, stitch them either horizontally or vertically, and produce single frame as output. If frames are not all the same size they are justified with each other - by default they are centered, but can also be flushed with a specified edge.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--horizontal, -H</dt> 
<dd>Stitch frames horizontally.</dd> 
<dt>--vertical, -V</dt> 
<dd>Stitch frames vertically.</dd> 
<dt>-j &lt;type&gt;</dt> 
<dd>Specify justification of input frames. Predefined types are: min, max, center.</dd> 
<dt>-R &lt;val&gt;, -G &lt;val&gt;, -B &lt;val&gt;</dt> 
<dd>Color of an extra space in a resulting image. Default color is black, and if some of the components is not specified, its value is set to 0.0.</dd> 
<dt>-Y &lt;val&gt;</dt> 
<dd>Color of an extra space in luminance mode.</dd> 
<dt>--help, -h</dt> 
<dd>Print a list of commandline options.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsinmulti anim1_%04d.hdr anim2_%04d.hdr -- pfscat @1 @2 --vertical</dt> 
<dd>Stitch two hdr animations in vertical alignment. 'pfscat' is taken as an argument by 'pfsinmulti', therefore it must be preceded with '--'. Number of @1 @2 ... @n arguments must be the same as number of animations to combine.</dd>
</dl> <h2>NOTES</h2>
<p>Note that either --horizontal or --vertical option must be specified.</p> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1) <b>pfsout</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to Dorota Zdrojewska &lt;dzdrojewska@wi.ps.pl&gt;.	</p>
