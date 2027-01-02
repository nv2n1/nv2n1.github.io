---
title: "exrenvmap(1)"
name: "exrenvmap"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exrenvmap/"
description: "exrenvmap – for creating OpenEXR environment maps."
---

<p>exrenvmap – for creating OpenEXR environment maps.</p> <h2>SYNOPSIS</h2>
<pre><code>exrenvmap [options] infile outfile</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>exrenvmap</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>exrenvmap</b> converts OpenEXR latitude-longitude environment maps into cube-face environment maps or vice versa.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b></dt> 
<dd>produces a ONE_LEVEL output file (default)</dd> 
<dt><b>-m</b></dt> 
<dd>produces a MIPMAP_LEVELS output file</dd> 
<dt><b>-c</b></dt> 
<dd>the output file will be a cube-face environment map (default)</dd> 
<dt><b>-l</b></dt> 
<dd>the output file will be a latitude-longitude environment map</dd> 
<dt><b>-w x</b></dt> 
<dd>sets the width of the output image to x pixels (default is 256). The height of the output image will be x*6 pixels for a cube-face map, or x/2 pixels for a latitude-longitude map.</dd> 
<dt><b>-f r n</b></dt> 
<dd>sets the antialiasing filter radius to r (default is 1.0) and the sampling rate to n by n (default is 5 by 5). Increasing r makes the output image blurrier; decreasing r makes the image sharper but may cause aliasing. Increasing n improves antialiasing, but generating the output image takes longer.</dd> 
<dt><b>-t x y</b></dt> 
<dd>sets the output file's tile size to x by y pixels (default is 64 by 64)</dd> 
<dt><b>-p t b</b></dt> 
<dd>if the input image is a latitude-longitude map, pad the image at the top and bottom with t*h and b*h extra scan lines, where h is the height of the input image. This is useful for images from 360-degree panoramic scans that cover less than 180 degrees vertically.</dd> 
<dt><b>-d</b></dt> 
<dd>sets level size rounding to ROUND_DOWN (default)</dd> 
<dt><b>-u</b></dt> 
<dd>sets level size rounding to ROUND_UP</dd> 
<dt><b>-z x</b></dt> 
<dd>sets the data compression method to x (none/rle/zip/piz/pxr24, default is zip)</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-h</b></dt> 
<dd>prints these options  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Andrew Lau &lt;netsnipe@users.sourceforge.net&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
