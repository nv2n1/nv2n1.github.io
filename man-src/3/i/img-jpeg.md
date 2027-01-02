---
title: "img-jpeg(3)"
name: "img-jpeg"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img-jpeg/"
description: "img-jpeg – Joint Picture Expert Group format (jpeg)"
---

<p>img-jpeg – Joint Picture Expert Group format (jpeg)</p> <h2>SYNOPSIS</h2>
<p>package require img::jpeg ?2.1?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><b>package require img::jpeg</b></p>
<p>Like all packages of <b>Img</b> it does <i>not</i> provide new commands, but extends the existing <b>Tk</b> command <b>image</b>, so that it supports files containing raster images in the Joint Picture Expert Group format (jpeg). More specifically <b>img::jpeg</b> extends <b>Tk</b>'s <i>photo</i> [https://www.tcl.tk/man/tcl9.0/TkCmd/photo.html] image type.</p>
<p>The name of the new format handler is <b>jpeg</b>. This handler provides new additional configuration options. See section <b>Options</b> for more detailed explanations.</p>
<p>All of the above means that in a call like <b>image</b> <b>create photo</b> ?<i>name</i>? ?<i>options</i>?</p>
<dl> 
<dt>[1]</dt> 
<dd>Image data in jpeg format (options <b>-data</b> and <b>-file</b>) is detected automatically.</dd> 
<dt>[2]</dt> 
<dd>The format name <b>jpeg</b> is recognized by the option <b>-format</b>.</dd>
</dl>
<p>In addition the value of option <b>-format</b> is treated as a list and may contain any of the special options listed in section <b>Options</b>.</p>
<p>The package <b>img::jpeg</b> is a sub-package of <b>Img</b>. It can be loaded as a part of the complete Img support, via <b>package require Img</b>, or on its own, via <b>package require img::jpeg</b>.</p> <h2>NOTES</h2>
<dl> 
<dt>[1]</dt> 
<dd>Chapter <i>Image Metadata</i> of the <b>Img</b> manual page describes the parameters of the resolution related options.</dd>
</dl> <h2>OPTIONS</h2>
<p>The handler provides the following options:</p>
<dl> 
<dt><b>-verbose</b> <i>bool</i></dt> 
<dd>This option is supported for reading and writing. Available since version 2.0. <p>If set to <b>true</b>, additional information about the read or written image is printed to stdout. Default is <b>false</b>.</p> </dd> 
<dt><b>-fast</b></dt> 
<dd>This option is supported for reading only. Available since version 1.2.4. <p>If specified, it activates a processing mode which is fast, but provides only low-quality information.</p> </dd> 
<dt><b>-grayscale</b></dt> 
<dd>This option is supported for reading and writing. Available since version 1.2.4. <p>Usage of this option forces incoming images to grayscale and written images will be monochrome.</p> </dd> 
<dt><b>-optimize</b></dt> 
<dd>This option is supported for writing only. Available since version 1.2.4. <p>If specified, it causes the writer to optimize the Huffman table used to encode the JPEG coefficients.</p> </dd> 
<dt><b>-progressive</b></dt> 
<dd>This option is supported for writing only. Available since version 1.2.4. <p>If specified, it causes the creation of a <i>progressive</i> JPEG file.</p> </dd> 
<dt><b>-quality</b> <i>n</i></dt> 
<dd>This option is supported for writing only. Available since version 1.2.4. <p>It specifies the compression level as a quality percentage. The higher the quality, the less the compression. The nominal range for <i>n</i> is <b>0</b>...<b>100</b>. Useful values are in the range <b>5</b>...<b>95</b>. The default value is <b>75</b>.</p> </dd> 
<dt><b>-smooth</b> <i>n</i></dt> 
<dd>This option is supported for writing only. Available since version 1.2.4. <p>When used the writer will smooth the image before performing the compression. Values in the <b>10</b>...<b>30</b> are usually enough. The default is <b>0</b>, i.e no smoothing.</p> </dd> 
<dt><b>-resolution</b> <i>xres</i> ?<i>yres</i>?</dt> 
<dd>This option is supported for writing only. Available since version 2.0. <p>Set the resolution values of the written image file. If <i>yres</i> is not specified, it is set to the value of <i>xres</i>.</p> <p>If option is not specified, the <i>DPI</i> and <i>aspect</i> values of the metadata dictionary are written. If no metadata values are available, no resolution values are written.</p> </dd> 
<dt><b>-xresolution</b> <i>xres</i></dt> 
<dd>This option is supported for writing only. Available since version 2.0. <p>Set the horizontal resolution value of the written image file.</p> </dd> 
<dt><b>-yresolution</b> <i>yres</i></dt> 
<dd>This option is supported for writing only. Available since version 2.0. <p>Set the vertical resolution value of the written image file.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>img, img-bmp, img-dted, img-flir, img-gif, img-ico, img-jpeg, img-pcx, img-pixmap, img-png, img-ppm, img-ps, img-raw, img-sgi, img-sun, img-tga, img-tiff, img-window, img-xbm, img-xpm</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1995-2025 Jan Nijtmans &lt;nijtmans@users.sourceforge.net&gt;
Copyright (c) 2002-2025 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2003-2025 Paul Obermeier &lt;obermeier@users.sourceforge.net&gt;
</pre>
