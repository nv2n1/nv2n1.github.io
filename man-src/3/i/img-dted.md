---
title: "img-dted(3)"
name: "img-dted"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img-dted/"
description: "img-dted – Digital Terrain Elevation Data format (dted)"
---

<p>img-dted – Digital Terrain Elevation Data format (dted)</p> <h2>SYNOPSIS</h2>
<p>package require img::dted ?2.1?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><b>package require img::dted</b></p>
<p>Like all packages of <b>Img</b> it does <i>not</i> provide new commands, but extends the existing <b>Tk</b> command <b>image</b>, so that it supports files containing raster images in the Digital Terrain Elevation Data format (dted). More specifically <b>img::dted</b> extends <b>Tk</b>'s <i>photo</i> [https://www.tcl.tk/man/tcl9.0/TkCmd/photo.html] image type.</p>
<p>The name of the new format handler is <b>dted</b>. This handler provides new additional configuration options. See section <b>Options</b> for more detailed explanations.</p>
<p>All of the above means that in a call like <b>image</b> <b>create photo</b> ?<i>name</i>? ?<i>options</i>?</p>
<dl> 
<dt>[1]</dt> 
<dd>Image data in dted format (options <b>-data</b> and <b>-file</b>) is detected automatically.</dd> 
<dt>[2]</dt> 
<dd>The format name <b>dted</b> is recognized by the option <b>-format</b>.</dd>
</dl>
<p>In addition the value of option <b>-format</b> is treated as a list and may contain any of the special options listed in section <b>Options</b>.</p>
<p>The package <b>img::dted</b> is <i>not</i> loaded when doing a <b>package require Img</b>, but must be loaded explicitly via <b>package require img::dted</b>.</p> <h2>NOTES</h2>
<dl> 
<dt>[1]</dt> 
<dd>This format handler interprets DTED elevation files as grayscale images.</dd> 
<dt>[2]</dt> 
<dd>This format handler only supports read functionality.</dd>
</dl> <h2>OPTIONS</h2>
<p>The handler provides the following options:</p>
<dl> 
<dt><b>-verbose</b> <i>bool</i></dt> 
<dd>Available since version 1.4.0. <p>If set to <b>true</b>, additional information about the read data is printed to stdout. Default is <b>false</b>.</p> </dd> 
<dt><b>-min</b> <i>short</i></dt> 
<dd>Available since version 1.4.0. <p>Specify the minimum pixel value to be used for mapping the input data to 8-bit image values. If not specified or negative, the minimum value found in the image data.</p> </dd> 
<dt><b>-max</b> <i>short</i></dt> 
<dd>Available since version 1.4.0. <p>Specify the maximum pixel value to be used for mapping the input data to 8-bit image values. Default is the maximum value found in the elevation data. If not specified or negative, the maximum value found in the image data.</p> </dd> 
<dt><b>-gamma</b> <i>double</i></dt> 
<dd>Available since version 1.4.0. <p>Specify a gamma correction to be applied when mapping the input data to 8-bit image values. Default is <b>1.0</b>.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>img, img-bmp, img-dted, img-flir, img-gif, img-ico, img-jpeg, img-pcx, img-pixmap, img-png, img-ppm, img-ps, img-raw, img-sgi, img-sun, img-tga, img-tiff, img-window, img-xbm, img-xpm</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1995-2025 Jan Nijtmans &lt;nijtmans@users.sourceforge.net&gt;
Copyright (c) 2002-2025 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2003-2025 Paul Obermeier &lt;obermeier@users.sourceforge.net&gt;
</pre>
