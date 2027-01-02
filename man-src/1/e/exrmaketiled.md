---
title: "exrmaketiled(1)"
name: "exrmaketiled"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exrmaketiled/"
description: "exrmaketiled – for generating tiled and rip/mipmapped images."
---

<p>exrmaketiled – for generating tiled and rip/mipmapped images.</p> <h2>SYNOPSIS</h2>
<pre><code>exrmaketiled [options] infile outfile</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>exrmaketiled</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>exrmaketiled</b> reads an OpenEXR image from infile, produces a tiled version of the image, and saves the result in outfile.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b></dt> 
<dd>produces a ONE_LEVEL image (default)</dd> 
<dt><b>-m</b></dt> 
<dd>produces a MIPMAP_LEVELS multiresolution image</dd> 
<dt><b>-r</b></dt> 
<dd>produces a RIPMAP_LEVELS multiresolution image</dd> 
<dt><b>-f c</b></dt> 
<dd>when a MIPMAP_LEVELS or RIPMAP_LEVELS image is produced, image channel c will be resampled without low-pass filtering. This option can be specified multiple times to disable low-pass filtering for multiple channels.</dd> 
<dt><b>-t x y</b></dt> 
<dd>sets the tile size in the output image to x by y pixels (default is 64 by 64)</dd> 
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
