---
title: "img-png(3)"
name: "img-png"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img-png/"
description: "img-png – Portable Network Graphics format (png)"
---

<p>img-png – Portable Network Graphics format (png)</p> <h2>SYNOPSIS</h2>
<p>package require img::png ?2.1?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><b>package require img::png</b></p>
<p>Like all packages of <b>Img</b> it does <i>not</i> provide new commands, but extends the existing <b>Tk</b> command <b>image</b>, so that it supports files containing raster images in the Portable Network Graphics format (png). More specifically <b>img::png</b> extends <b>Tk</b>'s <i>photo</i> [https://www.tcl.tk/man/tcl9.0/TkCmd/photo.html] image type.</p>
<p>The name of the new format handler is <b>png</b>. This handler provides new additional configuration options. See section <b>Options</b> for more detailed explanations.</p>
<p>All of the above means that in a call like <b>image</b> <b>create photo</b> ?<i>name</i>? ?<i>options</i>?</p>
<dl> 
<dt>[1]</dt> 
<dd>Image data in png format (options <b>-data</b> and <b>-file</b>) is detected automatically.</dd> 
<dt>[2]</dt> 
<dd>The format name <b>png</b> is recognized by the option <b>-format</b>.</dd>
</dl>
<p>In addition the value of option <b>-format</b> is treated as a list and may contain any of the special options listed in section <b>Options</b>.</p>
<p>The package <b>img::png</b> is a sub-package of <b>Img</b>. It can be loaded as a part of the complete Img support, via <b>package require Img</b>, or on its own, via <b>package require img::png</b>.</p> <h2>NOTES</h2>
<dl> 
<dt>[1]</dt> 
<dd>Chapter <i>Image Metadata</i> of the <b>Img</b> manual page describes the parameters of the resolution related options.</dd>
</dl> <h2>OPTIONS</h2>
<p>The handler provides the following options:</p>
<dl> 
<dt><b>-verbose</b> <i>bool</i></dt> 
<dd>This option is supported for reading and writing. Available since version 1.4.6. <p>If set to <b>true</b>, additional information about the read or written image is printed to stdout. Default is <b>false</b>.</p> </dd> 
<dt><b>-alpha</b> <i>double</i></dt> 
<dd>This option is supported for reading only. Available since version 1.4.2. <p>An additional alpha filtering value for the overall image, which allows the background on which the image is displayed to show through. This usually also has the effect of desaturating the image. The alpha value must be between 0.0 and 1.0. Specifying an alpha value, overrides the setting of the <b>-withalpha</b> flag, i.e. reading a file which has no alpha channel (Grayscale, RGB) will add an alpha channel to the image independent of the <b>-withalpha</b> flag setting.</p> </dd> 
<dt><b>-gamma</b> <i>double</i></dt> 
<dd>This option is supported for reading only. Available since version 1.4.6. <p>Use the specified gamma value when reading an image. This option overwrites gamma values specified in the file. If this option is not specified and no gamma value is in the file, a default value of 1.0 is used.</p> </dd> 
<dt><b>-withalpha</b> <i>bool</i></dt> 
<dd>This option is supported for reading and writing. Available since version 1.4.1. <p>If set to <b>false</b>, an alpha channel is ignored during reading or writing. Default is <b>true</b>.</p> <p><i>Note:</i> This option was named <b>-matte</b> in previous versions and is still recognized.</p> </dd> 
<dt><b>-resolution</b> <i>xres</i> ?<i>yres</i>?</dt> 
<dd>This option is supported for writing only. Available since version 2.0. <p>Set the resolution values of the written image file. If <i>yres</i> is not specified, it is set to the value of <i>xres</i>.</p> <p>If option is not specified, the <i>DPI</i> and <i>aspect</i> values of the metadata dictionary are written. If no metadata values are available, no resolution values are written.</p> </dd> 
<dt><b>-xresolution</b> <i>xres</i></dt> 
<dd>This option is supported for writing only. Available since version 2.0. <p>Set the horizontal resolution value of the written image file.</p> </dd> 
<dt><b>-yresolution</b> <i>yres</i></dt> 
<dd>This option is supported for writing only. Available since version 2.0. <p>Set the vertical resolution value of the written image file.</p> </dd> 
<dt><b>-tag</b> <i>key</i> <i>value</i></dt> 
<dd>This option is supported for writing only. Available since version 2.0. <p>Each key-value pair will be written as a named text chunk where the key provides the name of the chunk and the value its contents. Currently the maximum number of <b>-tag</b> specifications are 10.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>img, img-bmp, img-dted, img-flir, img-gif, img-ico, img-jpeg, img-pcx, img-pixmap, img-png, img-ppm, img-ps, img-raw, img-sgi, img-sun, img-tga, img-tiff, img-window, img-xbm, img-xpm</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1995-2025 Jan Nijtmans &lt;nijtmans@users.sourceforge.net&gt;
Copyright (c) 2002-2025 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2003-2025 Paul Obermeier &lt;obermeier@users.sourceforge.net&gt;
</pre>
