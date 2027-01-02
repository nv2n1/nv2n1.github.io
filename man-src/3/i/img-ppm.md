---
title: "img-ppm(3)"
name: "img-ppm"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img-ppm/"
description: "img-ppm – Portable pixmap format (ppm)"
---

<p>img-ppm – Portable pixmap format (ppm)</p> <h2>SYNOPSIS</h2>
<p>package require img::ppm ?2.1?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><b>package require img::ppm</b></p>
<p>Like all packages of <b>Img</b> it does <i>not</i> provide new commands, but extends the existing <b>Tk</b> command <b>image</b>, so that it supports files containing raster images in the Portable pixmap format (ppm). More specifically <b>img::ppm</b> extends <b>Tk</b>'s <i>photo</i> [https://www.tcl.tk/man/tcl9.0/TkCmd/photo.html] image type.</p>
<p>The name of the new format handler is <b>ppm</b>. This handler provides additional configuration options. See section <b>Options</b> for more detailed explanations.</p>
<p>All of the above means that in a call like <b>image</b> <b>create photo</b> ?<i>name</i>? ?<i>options</i>?</p>
<dl> 
<dt>[1]</dt> 
<dd>Image data in ppm format (options <b>-data</b> and <b>-file</b>) is detected automatically.</dd> 
<dt>[2]</dt> 
<dd>The format name <b>ppm</b> is recognized by the option <b>-format</b>.</dd>
</dl>
<p>In addition the value of option <b>-format</b> is treated as a list and may contain any of the special options listed in section <b>Options</b>.</p>
<p>The package <b>img::ppm</b> is a sub-package of <b>Img</b>. It can be loaded as a part of the complete Img support, via <b>package require Img</b>, or on its own, via <b>package require img::ppm</b>.</p> <h2>SUPPORTED TYPES</h2>
<p>This handler supports the PPM (Truecolor) and PGM (Grayscale) image formats. There are two types of PPM/PGM files: Binary and ASCII. The values stored in PPM/PGM files can be unsigned 8-bit or unsigned 16-bit values.</p>
<ul> <li>Grayscale (PGM): 8-bit and 16-bit, 1 channel per pixel.</li> <li>Truecolor (PPM): 8-bit and 16-bit, 3 channels per pixel.</li>
</ul>
 <pre> Image             |     Read      |     Write     |
 type              | -file | -data | -file | -data |
 ---------------------------------------------------
 PGM  8-bit ASCII  | Yes   | Yes   | No    | No    |
 PGM  8-bit BINARY | Yes   | Yes   | No    | No    |
 PGM 16-bit ASCII  | Yes   | Yes   | No    | No    |
 PGM 16-bit BINARY | Yes   | Yes   | No    | No    |
 PPM  8-bit ASCII  | Yes   | Yes   | Yes   | Yes   |
 PPM  8-bit BINARY | Yes   | Yes   | Yes   | Yes   |
 PPM 16-bit ASCII  | Yes   | Yes   | No    | No    |
 PPM 16-bit BINARY | Yes   | Yes   | No    | No    |
</pre> <h2>OPTIONS</h2>
<p>The handler provides the following options:</p>
<dl> 
<dt><b>-verbose</b> <i>bool</i></dt> 
<dd>This option is supported for reading and writing. Available since version 1.4.0. <p>If set to <b>true</b>, additional information about the read or written image is printed to stdout. Default is <b>false</b>.</p> </dd> 
<dt><b>-scanorder</b> <i>string</i></dt> 
<dd>This option is supported for reading only. Available since version 1.4.0. <p>Specify the scanline order of the input image. Possible values: <b>TopDown</b> or <b>BottomUp</b>. Default is <b>TopDown</b>.</p> </dd> 
<dt><b>-min</b> <i>double</i></dt> 
<dd>This option is supported for reading only. Available since version 1.4.0. <p>Specify the minimum pixel value to be used for mapping 16-bit input data to 8-bit image values. If not specified or negative, the minimum value found in the image data.</p> </dd> 
<dt><b>-max</b> <i>float</i></dt> 
<dd>This option is supported for reading only. Available since version 1.4.0. <p>Specify the maximum pixel value to be used for mapping 16-bit input data to 8-bit image values. If not specified or negative, the maximum value found in the image data.</p> </dd> 
<dt><b>-gamma</b> <i>double</i></dt> 
<dd>This option is supported for reading only. Available since version 1.4.0. <p>Specify a gamma correction to be applied when mapping 16-bit input data to 8-bit image values. Default is <b>1.0</b>.</p> </dd> 
<dt><b>-ascii</b> <i>bool</i></dt> 
<dd>This option is supported for writing only. Available since version 1.4.0. <p>If set to <b>true</b>, the file is written in PPM 8-bit ASCII format (P3). Default is <b>false</b>, i.e. write in PPM 8-bit binary format (P6).</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>img, img-bmp, img-dted, img-flir, img-gif, img-ico, img-jpeg, img-pcx, img-pixmap, img-png, img-ppm, img-ps, img-raw, img-sgi, img-sun, img-tga, img-tiff, img-window, img-xbm, img-xpm</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1995-2025 Jan Nijtmans &lt;nijtmans@users.sourceforge.net&gt;
Copyright (c) 2002-2025 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2003-2025 Paul Obermeier &lt;obermeier@users.sourceforge.net&gt;
</pre>
