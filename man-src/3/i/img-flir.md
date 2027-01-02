---
title: "img-flir(3)"
name: "img-flir"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img-flir/"
description: "img-flir – FLIR FPF Public Image format (flir)"
---

<p>img-flir – FLIR FPF Public Image format (flir)</p> <h2>SYNOPSIS</h2>
<p>package require img::flir ?2.1?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><b>package require img::flir</b></p>
<p>Like all packages of <b>Img</b> it does <i>not</i> provide new commands, but extends the existing <b>Tk</b> command <b>image</b>, so that it supports files containing raster images in the FLIR FPF Public Image format (flir). More specifically <b>img::flir</b> extends <b>Tk</b>'s <i>photo</i> [https://www.tcl.tk/man/tcl9.0/TkCmd/photo.html] image type.</p>
<p>The name of the new format handler is <b>flir</b>. This handler provides new additional configuration options. See section <b>Options</b> for more detailed explanations.</p>
<p>All of the above means that in a call like <b>image</b> <b>create photo</b> ?<i>name</i>? ?<i>options</i>?</p>
<dl> 
<dt>[1]</dt> 
<dd>Image data in flir format (options <b>-data</b> and <b>-file</b>) is detected automatically.</dd> 
<dt>[2]</dt> 
<dd>The format name <b>flir</b> is recognized by the option <b>-format</b>.</dd>
</dl>
<p>In addition the value of option <b>-format</b> is treated as a list and may contain any of the special options listed in section <b>Options</b>.</p>
<p>The package <b>img::flir</b> is <i>not</i> loaded when doing a <b>package require Img</b>, but must be loaded explicitly via <b>package require img::flir</b>.</p> <h2>NOTES</h2>
<dl> 
<dt>[1]</dt> 
<dd>This format handler interprets FLIR temperature files as grayscale images.</dd> 
<dt>[2]</dt> 
<dd>Temperature values specified as short, int, float and double are supported.</dd> 
<dt>[3]</dt> 
<dd>This format handler only supports read functionality.</dd>
</dl> <h2>OPTIONS</h2>
<p>The handler provides the following options:</p>
<dl> 
<dt><b>-verbose</b> <i>bool</i></dt> 
<dd>Available since version 1.4.9. <p>If set to <b>true</b>, additional information about the read data is printed to stdout. Default is <b>false</b>.</p> </dd> 
<dt><b>-map</b> <i>string</i></dt> 
<dd>Available since version 1.4.9. <p>Specify the mode when mapping the 16, 32 or 64-bit temperature values to 8-bit grayscale values for displaying. Possible values: <b>none</b>, <b>minmax</b>, <b>agc</b>. Default mode is <b>minmax</b>.</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>If mode is set to <b>none</b>, no mapping of input values is done. Use this mode, if the input values are already in the range of 0 ..255. When using mode <b>none</b>, no information about the minimum and maximum input values is gathered during reading and therefore no verbose output is printed. On the other hand reading the input data is faster.</dd> 
<dt>[2]</dt> 
<dd>Mode <b>minmax</b> maps the minimum and maximum input data to 256 grayscale values.</dd> 
<dt>[3]</dt> 
<dd>Mode <b>agc</b> applies an automatic gain control algorithmn to the input values. Currently implemented for 1-channel 32-bit float images only.</dd>
</dl> <dl> 
<dt><b>-min</b> <i>double</i></dt> 
<dd>Available since version 1.4.9. <p>Specify the minimum pixel value to be used for mapping the input data to 8-bit image values. If not specified or negative, the minimum value found in the image data. Valid for mapping mode: <b>minmax</b>.</p> </dd> 
<dt><b>-max</b> <i>double</i></dt> 
<dd>Available since version 1.4.9. <p>Specify the maximum pixel value to be used for mapping the input data to 8-bit image values. If not specified or negative, the maximum value found in the image data. Valid for mapping mode: <b>minmax</b>.</p> </dd> 
<dt><b>-gamma</b> <i>double</i></dt> 
<dd>Available since version 1.4.9. <p>Specify a gamma correction to be applied when mapping the input data to 8-bit image values. Default is <b>1.0</b>. Valid for mapping modes: <b>minmax</b> and <b>agc</b>.</p> </dd> 
<dt><b>-saturation</b> <i>double</i></dt> 
<dd>Available since version 1.4.9. <p>The supplied value specifies the saturation value, i.e. all input values greater than the saturation value are mapped to white. If not specified or negative, do not use saturation. Valid for mapping mode: <b>agc</b>.</p> </dd> 
<dt><b>-cutoff</b> <i>double</i></dt> 
<dd>Available since version 1.4.9. <p>The supplied value specifies the cut-off value in percent. The cut-off value specifies, how many pixels from the lower and upper part of the histogram are not considered for mapping. This option is useful, if there are some hot or cold spots in the image. Default is <b>3.0</b>. Valid for mapping mode: <b>agc</b>.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>img, img-bmp, img-dted, img-flir, img-gif, img-ico, img-jpeg, img-pcx, img-pixmap, img-png, img-ppm, img-ps, img-raw, img-sgi, img-sun, img-tga, img-tiff, img-window, img-xbm, img-xpm</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1995-2025 Jan Nijtmans &lt;nijtmans@users.sourceforge.net&gt;
Copyright (c) 2002-2025 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2003-2025 Paul Obermeier &lt;obermeier@users.sourceforge.net&gt;
</pre>
