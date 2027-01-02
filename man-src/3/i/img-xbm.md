---
title: "img-xbm(3)"
name: "img-xbm"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img-xbm/"
description: "img-xbm – X Windows Bitmap format (xbm)"
---

<p>img-xbm – X Windows Bitmap format (xbm)</p> <h2>SYNOPSIS</h2>
<p>package require img::xbm ?2.1?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><b>package require img::xbm</b></p>
<p>Like all packages of <b>Img</b> it does <i>not</i> provide new commands, but extends the existing <b>Tk</b> command <b>image</b>, so that it supports files containing raster images in the X Windows Bitmap format (xbm). More specifically <b>img::xbm</b> extends <b>Tk</b>'s <i>photo</i> [https://www.tcl.tk/man/tcl9.0/TkCmd/photo.html] image type.</p>
<p>The name of the new format handler is <b>xbm</b>. This handler provides new additional configuration options. See section <b>Options</b> for more detailed explanations.</p>
<p>All of the above means that in a call like <b>image</b> <b>create photo</b> ?<i>name</i>? ?<i>options</i>?</p>
<dl> 
<dt>[1]</dt> 
<dd>Image data in xbm format (options <b>-data</b> and <b>-file</b>) is detected automatically.</dd> 
<dt>[2]</dt> 
<dd>The format name <b>xbm</b> is recognized by the option <b>-format</b>.</dd>
</dl>
<p>In addition the value of option <b>-format</b> is treated as a list and may contain any of the special options listed in section <b>Options</b>.</p>
<p>The package <b>img::xbm</b> is a sub-package of <b>Img</b>. It can be loaded as a part of the complete Img support, via <b>package require Img</b>, or on its own, via <b>package require img::xbm</b>.</p> <h2>OPTIONS</h2>
<p>The handler provides the following options:</p>
<dl> 
<dt><b>-verbose</b> <i>bool</i></dt> 
<dd>This option is supported for reading and writing. Available since version 2.0. <p>If set to <b>true</b>, additional information about the read or written image is printed to stdout. Default is <b>false</b>.</p> </dd> 
<dt><b>-foreground</b> <i>string</i></dt> 
<dd>This option is supported for reading only. Available since version 1.4.15. <p>Set the foreground color of the bitmap. Default value is black. The color string may be given in a format as accepted by <b>Tk_GetColor</b>.</p> </dd> 
<dt><b>-background</b> <i>string</i></dt> 
<dd>This option is supported for reading only. Available since version 1.4.15. <p>Set the background color of the bitmap. Default value is transparent. The color string may be given in a format as accepted by <b>Tk_GetColor</b>.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>img, img-bmp, img-dted, img-flir, img-gif, img-ico, img-jpeg, img-pcx, img-pixmap, img-png, img-ppm, img-ps, img-raw, img-sgi, img-sun, img-tga, img-tiff, img-window, img-xbm, img-xpm</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1995-2025 Jan Nijtmans &lt;nijtmans@users.sourceforge.net&gt;
Copyright (c) 2002-2025 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2003-2025 Paul Obermeier &lt;obermeier@users.sourceforge.net&gt;
</pre>
