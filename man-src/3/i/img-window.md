---
title: "img-window(3)"
name: "img-window"
section: "3"
letter: "i"
url: "/docs/linux/man/3-img-window/"
description: "img-window – Tk window grab (window)"
---

<p>img-window – Tk window grab (window)</p> <h2>SYNOPSIS</h2>
<p>package require img::window ?2.1?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The package <b>img::window</b> is a sub-package of <b>Img</b>. It can be loaded as a part of the complete Img support, via <b>package require Img</b>, or on its own, via <b>package require img::window</b>.</p>
<p>Like all packages of <b>Img</b> it does <i>not</i> provide new commands, but extends the existing <b>Tk</b> command <b>image</b>. More specifically <b>img::window</b> extends <b>Tk</b>'s <b>photo</b> image type.</p>
<p>The name of the new format handler is <b>window</b>.</p>
<p>This handler does not provide additional configuration options. This handler is special. Instead of reading or writing image data from a file or string, it stores the contents of a Tk window in a photo image.</p>
<p>All of the above means that in a call like <b>image</b> <b>create photo</b> ?<i>name</i>? ?<i>options</i>?</p>
<dl> 
<dt>[1]</dt> 
<dd>Image data in window format (option <b>-data</b>) is detected automatically. Image data is considered to be in the <b>window</b> format, if the value given to option <b>-data</b> is the name of an existing Tk window. <p>Note that the standard option <b>-file</b> is not supported by this handler.</p> </dd> 
<dt>[2]</dt> 
<dd>The format name <b>window</b> is recognized by the option <b>-format</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>img, img-bmp, img-dted, img-flir, img-gif, img-ico, img-jpeg, img-pcx, img-pixmap, img-png, img-ppm, img-ps, img-raw, img-sgi, img-sun, img-tga, img-tiff, img-window, img-xbm, img-xpm</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1995-2025 Jan Nijtmans &lt;nijtmans@users.sourceforge.net&gt;
Copyright (c) 2002-2025 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2003-2025 Paul Obermeier &lt;obermeier@users.sourceforge.net&gt;
</pre>
