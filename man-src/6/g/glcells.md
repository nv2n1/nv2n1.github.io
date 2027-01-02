---
title: "glcells(6)"
name: "glcells"
section: "6"
letter: "g"
url: "/docs/linux/man/6-glcells/"
description: "glcells – growing cells graphics hack"
---

<p>glcells – growing cells graphics hack</p> <h2>SYNOPSIS</h2>
<pre><code>glcells [--display host:display.screen] [--window] [--root] [--window-id number][--install] [--visual visual] [--delay num] [--pause num] [--maxcells num] [--radius num] [--seeds num] [--quality num] [--minfood num] [--maxfood num] [--divideage num] [--mindist num] [--keepold] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>glcells</i> program draws cells that divide exponentially, eat and eventually die.</p> <h2>OPTIONS</h2>
<p><i>glcells</i> accepts the following options:</p>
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
<dt><b>--pause <i>num</i><i></i></b></dt> 
<dd>Specifies the pause at the end of the animation (all cells dead or maximum amount of cells reached). Unit is in frames, default 20.</dd> 
<dt><b>--maxcells <i>num</i><i></i></b></dt> 
<dd>Specifies the maximum number of cells on screen (dead cells also count, even if invisible). Default is 800.</dd> 
<dt><b>--radius <i>num</i><i></i></b></dt> 
<dd>Specifies the radius of the cells. Default is 40.</dd> 
<dt><b>--seeds <i>num</i><i></i></b></dt> 
<dd>Specifies the number of cells when animation starts. Default is 1.</dd> 
<dt><b>--quality <i>num</i><i></i></b></dt> 
<dd>Specifies subdivision quality of the spheres used to draw the cells [0...5]. Default is 3.</dd> 
<dt><b>--minfood <i>num</i><i></i></b></dt> 
<dd>Food is ditributed randomly on the screen (Yes, the cells need to eat). This parameter specifies the minimum amount of food per pixel. Default is 5.</dd> 
<dt><b>--maxfood <i>num</i><i></i></b></dt> 
<dd>Food is ditributed randomly on the screen (Yes, the cells need to eat). This parameter specifies the maximum amount of food per pixel. Default is 20.</dd> 
<dt><b>--divideage <i>num</i><i></i></b></dt> 
<dd>Specifies the minimum age in frames a cell needs to have before being able to divide. Default is 20</dd> 
<dt><b>--mindist <i>num</i><i></i></b></dt> 
<dd>Specifies the minimum distance between cells. Default 1.4</dd> 
<dt><b>--delay <i>num</i></b></dt> 
<dd>How long to pause between frames. Default is 20000, or 0.02 second.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Draw wireframe only.</dd> 
<dt><b>--keepold</b></dt> 
<dd>Dead cells stay on screen.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1) <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1), <br/> http://www.mtoussaint.de/bits.html</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007 by Matthias Toussaint. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Matthias Toussaint &lt;glcells@mtoussaint.de&gt;, 17-Jun-2007</p>
