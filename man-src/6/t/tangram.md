---
title: "tangram(6)"
name: "tangram"
section: "6"
letter: "t"
url: "/docs/linux/man/6-tangram/"
description: "tangram – watch the computer solve tangram puzzles."
---

<p>tangram – watch the computer solve tangram puzzles.</p> <h2>SYNOPSIS</h2>
<pre><code>tangram [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--wireframe] [--viewing_time number] [--rotate] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>tangram</i> program uses a few basic shapes to build silhouettes of recognizable objects.</p> <h2>OPTIONS</h2>
<p><i>tangram</i> accepts the following options:</p>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 10000 (0.01 seconds.).</dd> 
<dt><b>--wireframe | --no-wireframe</b></dt> 
<dd>Render in wireframe instead of solid.</dd> 
<dt><b>--viewing_time <i>number</i></b></dt> 
<dd>Specify the length of time, in seconds, that the finished puzzle should be displayed. Default: 5</dd> 
<dt><b>--rotate | --no-rotate</b></dt> 
<dd>Rotate the camera around the puzzle.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd>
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
<p>Copyright © 2005 by Jeremy English. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jeremy English &lt;jhe@jeremyenglish.org&gt;</p>
