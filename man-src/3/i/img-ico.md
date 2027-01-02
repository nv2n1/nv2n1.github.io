---
title: "img-ico(3)"
name: "img-ico"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img-ico/"
description: "img-ico – Windows icon format (ico)"
---

<p>img-ico – Windows icon format (ico)</p> <h2>SYNOPSIS</h2>
<p>package require img::ico ?2.1?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><b>package require img::ico</b></p>
<p>Like all packages of <b>Img</b> it does <i>not</i> provide new commands, but extends the existing <b>Tk</b> command <b>image</b>, so that it supports files containing raster images in the Windows icon format (ico). More specifically <b>img::ico</b> extends <b>Tk</b>'s <i>photo</i> [https://www.tcl.tk/man/tcl9.0/TkCmd/photo.html] image type.</p>
<p>The name of the new format handler is <b>ico</b>. This handler provides new additional configuration options. See section <b>Options</b> for more detailed explanations.</p>
<p>All of the above means that in a call like <b>image</b> <b>create photo</b> ?<i>name</i>? ?<i>options</i>?</p>
<dl> 
<dt>[1]</dt> 
<dd>Image data in ico format (options <b>-data</b> and <b>-file</b>) is detected automatically.</dd> 
<dt>[2]</dt> 
<dd>The format name <b>ico</b> is recognized by the option <b>-format</b>.</dd>
</dl>
<p>In addition the value of option <b>-format</b> is treated as a list and may contain any of the special options listed in section <b>Options</b>.</p>
<p>The package <b>img::ico</b> is a sub-package of <b>Img</b>. It can be loaded as a part of the complete Img support, via <b>package require Img</b>, or on its own, via <b>package require img::ico</b>.</p> <h2>SUPPORTED TYPES</h2>
<p>This format handler supports the following image types:</p>
<ul> <li>1-bit pixels: Black and White.</li> <li>4-bit pixels: Grayscale or indexed.</li> <li>8-bit pixels: Grayscale or indexed.</li> <li>24-bit pixels: Truecolor (GBR, 8-bit channels).</li> <li>32-bit pixels: Truecolor (GBRA, 8-bit channels).</li>
</ul>
 <pre> Image  |     Read      |     Write     |
 type   | -file | -data | -file | -data |
 ----------------------------------------
  1-bit | Yes   | Yes   | No    | No    |
  4-bit | Yes   | Yes   | No    | No    |
  8-bit | Yes   | Yes   | Yes   | Yes   |
 24-bit | Yes   | Yes   | Yes   | Yes   |
 32-bit | Yes   | Yes   | No    | No    |
</pre> <h2>NOTES</h2>
<dl> 
<dt>[1]</dt> 
<dd>Chapter <i>Multi-page Images</i> of the <b>Img</b> manual page describes the handling of images with multiple pages.</dd>
</dl> <h2>OPTIONS</h2>
<p>The handler provides the following options:</p>
<dl> 
<dt><b>-verbose</b> <i>bool</i></dt> 
<dd>This option is supported for reading and writing. Available since version 1.3. <p>If set to <b>true</b>, additional information about the read or written image is printed to stdout. Default is <b>false</b>.</p> </dd> 
<dt><b>-index</b> <i>integer</i></dt> 
<dd>This option is supported for reading only. Available since version 1.3. <p>Read the page at specified index. The first page is at index <b>0</b>. Default is <b>0</b>.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>img, img-bmp, img-dted, img-flir, img-gif, img-ico, img-jpeg, img-pcx, img-pixmap, img-png, img-ppm, img-ps, img-raw, img-sgi, img-sun, img-tga, img-tiff, img-window, img-xbm, img-xpm</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1995-2025 Jan Nijtmans &lt;nijtmans@users.sourceforge.net&gt;
Copyright (c) 2002-2025 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2003-2025 Paul Obermeier &lt;obermeier@users.sourceforge.net&gt;
</pre>
