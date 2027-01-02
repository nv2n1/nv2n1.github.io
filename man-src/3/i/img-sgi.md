---
title: "img-sgi(3)"
name: "img-sgi"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img-sgi/"
description: "img-sgi – Silicon Graphics format (sgi)"
---

<p>img-sgi – Silicon Graphics format (sgi)</p> <h2>SYNOPSIS</h2>
<p>package require img::sgi ?2.1?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><b>package require img::sgi</b></p>
<p>Like all packages of <b>Img</b> it does <i>not</i> provide new commands, but extends the existing <b>Tk</b> command <b>image</b>, so that it supports files containing raster images in the Silicon Graphics format (sgi). More specifically <b>img::sgi</b> extends <b>Tk</b>'s <i>photo</i> [https://www.tcl.tk/man/tcl9.0/TkCmd/photo.html] image type.</p>
<p>The name of the new format handler is <b>sgi</b>. This handler provides new additional configuration options. See section <b>Options</b> for more detailed explanations.</p>
<p>All of the above means that in a call like <b>image</b> <b>create photo</b> ?<i>name</i>? ?<i>options</i>?</p>
<dl> 
<dt>[1]</dt> 
<dd>Image data in sgi format (options <b>-data</b> and <b>-file</b>) is detected automatically.</dd> 
<dt>[2]</dt> 
<dd>The format name <b>sgi</b> is recognized by the option <b>-format</b>.</dd>
</dl>
<p>In addition the value of option <b>-format</b> is treated as a list and may contain any of the special options listed in section <b>Options</b>.</p>
<p>The package <b>img::sgi</b> is a sub-package of <b>Img</b>. It can be loaded as a part of the complete Img support, via <b>package require Img</b>, or on its own, via <b>package require img::sgi</b>.</p> <h2>SUPPORTED TYPES</h2>
<p>This format handler supports the following image types:</p>
<ul> <li>24-bit pixels: Truecolor (RGB, 8-bit channels).</li> <li>32-bit pixels: Truecolor with alpha channel (RGBA, 8-bit channels).</li> <li>48-bit pixels: Truecolor (RGB, 16-bit channels).</li> <li>64-bit pixels: Truecolor with alpha channel (RGBA, 16-bit channels).</li>
</ul>
<p>All images types may be either uncompressed or run-length encoded.</p> <pre> Type   |     Read      |     Write     |
        | -file | -data | -file | -data |
 ----------------------------------------
 24-bit | Yes   | Yes   | Yes   | Yes   |
 32-bit | Yes   | Yes   | Yes   | Yes   |
 48-bit | Yes   | Yes   | No    | No    |
 64-bit | Yes   | Yes   | No    | No    |
</pre> <h2>OPTIONS</h2>
<p>The handler provides the following options:</p>
<dl> 
<dt><b>-verbose</b> <i>bool</i></dt> 
<dd>This option is supported for reading and writing. Available since version 1.3. <p>If set to <b>true</b>, additional information about the read or written image is printed to stdout. Default is <b>false</b>.</p> </dd> 
<dt><b>-withalpha</b> <i>bool</i></dt> 
<dd>This option is supported for reading and writing. Available since version 1.3. <p>If set to <b>false</b>, an alpha channel is ignored during reading or writing. Default is <b>true</b>.</p> <p><i>Note:</i> This option was named <b>-matte</b> in previous versions and is still recognized.</p> </dd> 
<dt><b>-compression</b> <i>string</i></dt> 
<dd>This option is supported for writing only. Available since version 1.3. <p>Set the compression mode to either <b>none</b> or <b>rle</b>. Default is <b>rle</b>.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>img, img-bmp, img-dted, img-flir, img-gif, img-ico, img-jpeg, img-pcx, img-pixmap, img-png, img-ppm, img-ps, img-raw, img-sgi, img-sun, img-tga, img-tiff, img-window, img-xbm, img-xpm</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1995-2025 Jan Nijtmans &lt;nijtmans@users.sourceforge.net&gt;
Copyright (c) 2002-2025 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2003-2025 Paul Obermeier &lt;obermeier@users.sourceforge.net&gt;
</pre>
