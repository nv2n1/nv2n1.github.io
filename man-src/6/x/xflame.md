---
title: "xflame(6)"
name: "xflame"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xflame/"
description: "xflame – draws animated flames"
---

<p>xflame – draws animated flames</p> <h2>SYNOPSIS</h2>
<pre><code>xflame [--display host:display.screen] [--window] [--root] [--window-id number][--install] [--visual visual] [--foreground color] [--hspread int] [--vspread int] [--residual int] [--variance int] [--vartrend int] [--bloom --no-bloom] [--bitmap xbm-file] [--baseline int] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>xflame</i> program draws animated flames across the bottom of the screen. The flames occasionally flare up. If a bitmap is specified, that image will float above the flames, burning.</p> <h2>OPTIONS</h2>
<p><i>xflame</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i><i></i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--foreground <i>color</i><i> or </i><b>--fg</b><i> </i><i>color</i><i></i><i></i></b></dt> 
<dd>The color of the flames; default red. (The background color is always black.)</dd> 
<dt><b>--bitmap <i>filename</i><i></i></b></dt> 
<dd>Specifies the bitmap file to use (a monochrome XBM file.) The name &quot;none&quot; means not to use a bitmap at all. If unspecified, a built-in image will be used.</dd>
</dl>
<p>The other options are arcane. If someone would care to document them, that would be great.</p>
<dl> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996-1999 by Carsten Haitzler. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Primarily written by Carsten Haitzler &lt;raster@redhat.com&gt;. Modified over the years by Rahul Jain &lt;rahul@rice.edu&gt;, Daniel Zahn &lt;stumpy@religions.com&gt;, and Jamie Zawinski &lt;jwz@jwz.org&gt;.</p>
