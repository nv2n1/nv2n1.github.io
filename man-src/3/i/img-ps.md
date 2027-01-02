---
title: "img-ps(3)"
name: "img-ps"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img-ps/"
description: "img-ps – PostScript and PDF format (ps)"
---

<p>img-ps – PostScript and PDF format (ps)</p> <h2>SYNOPSIS</h2>
<p>package require img::ps ?2.1?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><b>package require img::ps</b></p>
<p>Like all packages of <b>Img</b> it does <i>not</i> provide new commands, but extends the existing <b>Tk</b> command <b>image</b>, so that it supports files containing raster images in the PostScript and PDF format (ps). More specifically <b>img::ps</b> extends <b>Tk</b>'s <i>photo</i> [https://www.tcl.tk/man/tcl9.0/TkCmd/photo.html] image type.</p>
<p>The name of the new format handler is <b>ps</b>. This handler provides new additional configuration options. See section <b>Options</b> for more detailed explanations.</p>
<p>Note that this package provides a <b>pdf</b> handler too, i.e. a handler for the Adobe Portable Document Format. That handler accepts the same options as the <b>ps</b> handler.</p>
<p>The package delegates the actual conversion of data in PostScript and PDF format into a raster image to the GhostScript application. It therefore depends upon the presence of program <b>gs</b> on Unix and <b>gswin64c.exe</b> in environment variable <b>PATH</b> and is non-functional, if GhostScript is not installed.</p>
<p>All of the above means that in a call like <b>image</b> <b>create photo</b> ?<i>name</i>? ?<i>options</i>?</p>
<dl> 
<dt>[1]</dt> 
<dd>Image data in PostScript and PDF format (options <b>-data</b> and <b>-file</b>) is detected automatically.</dd> 
<dt>[2]</dt> 
<dd>The format names <b>ps</b> and <b>pdf</b> are recognized by the option <b>-format</b>.</dd>
</dl>
<p>In addition the value for the option is treated as list and may contain any of the special options listed in section <b>Options</b>.</p>
<p>The package <b>img::ps</b> is <i>not</i> loaded when doing a <b>package require Img</b>, but must be loaded explicitly via <b>package require img::ps</b>.</p> <h2>NOTES</h2>
<dl> 
<dt>[1]</dt> 
<dd>This format handler only supports read functionality.</dd> 
<dt>[2]</dt> 
<dd>Chapter <i>Multi-page Images</i> of of the <b>Img</b> manual page describes the handling of images with multiple pages.</dd> 
<dt>[3]</dt> 
<dd>This format handler only supports a limited number of file types:</dd>
</dl> <ul> <li>PostScript files must have keyword <i>%%BoundingBox</i> in the file header. The syntax <i>%%BoundingBox (atend)</i> is not supported.</li> <li>PDF files are assumed to be of size DIN A4. It is recommend to use a specialized PDF extension like <i>tclMuPDF</i> [https://sourceforge.net/projects/irrational-numbers/files/tclMuPDF-2.x/].</li>
</ul> <h2>OPTIONS</h2>
<p>The handler provides the following options:</p>
<dl> 
<dt><b>-verbose</b> <i>bool</i></dt> 
<dd>Available since version 2.0. <p>If set to <b>true</b>, additional information about the read image is printed to stdout. Default is <b>false</b>.</p> </dd> 
<dt><b>-index</b> <i>integer</i></dt> 
<dd>Available since version 1.2.4. <p>Read the page at specified index. The first page is at index <b>0</b>. Default is <b>0</b>.</p> </dd> 
<dt><b>-zoom</b> <i>x</i> ?<i>y</i>?</dt> 
<dd>Available since version 1.2.4. <p>Scale image by specified double values. If <i>y</i> is not specified, it is set to the value of <i>x</i>. Default is <b>1.0</b>.</p> </dd> 
<dt><b>-gs</b> <i>string</i></dt> 
<dd>Available since version 2.0. <p>Specify the GhostScript executable program as absolute path.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>img, img-bmp, img-dted, img-flir, img-gif, img-ico, img-jpeg, img-pcx, img-pixmap, img-png, img-ppm, img-ps, img-raw, img-sgi, img-sun, img-tga, img-tiff, img-window, img-xbm, img-xpm</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1995-2025 Jan Nijtmans &lt;nijtmans@users.sourceforge.net&gt;
Copyright (c) 2002-2025 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2003-2025 Paul Obermeier &lt;obermeier@users.sourceforge.net&gt;
</pre>
