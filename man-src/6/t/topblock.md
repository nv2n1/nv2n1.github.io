---
title: "topblock(6)"
name: "topblock"
section: "6"
letter: "t"
url: "/docs/linux/man/6-topblock/"
description: "topblock – a 3D world of falling blocks that build up and up."
---

<p>topblock – a 3D world of falling blocks that build up and up.</p> <h2>SYNOPSIS</h2>
<pre><code>topblock [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--wireframe] [--fps] [--size number] [--spawn number] [--camX number] [--camY number] [--camZ number] [--rotate] [--no-carpet] [--no-nipples] [--blob] [--rotateSpeed number] [--follow] [--maxFalling number] [--resolution number] [--maxColors number] [--dropSpeed number] [--override]</code></pre><h2>DESCRIPTION</h2>
<p>Creates a world of falling blocks that build up and up.</p> <h2>OPTIONS</h2>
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
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd> 
<dt><b>--size <i>number</i></b></dt> 
<dd>Size of the base/carpet.</dd> 
<dt><b>--spawn <i>number</i></b></dt> 
<dd>Likeyhood of a new block being created per frame : 1 high, 1000 very low.</dd> 
<dt><b>--camX <i>number</i></b></dt> 
<dd>Initial camera X location in the world.</dd> 
<dt><b>--camY <i>number</i></b></dt> 
<dd>Initial camera Y location in the world.</dd> 
<dt><b>--camZ <i>number</i></b></dt> 
<dd>Initial camera Z location in the world.</dd> 
<dt><b>--rotate | -no-rotate</b></dt> 
<dd>Add/Remove rotation to/from the animation.</dd> 
<dt><b>--no-carpet</b></dt> 
<dd>Remove the base/carpet.</dd> 
<dt><b>--no-nipples</b></dt> 
<dd>Remove nipples on the blocks (also applies to udders) (has no effect in blob mode).</dd> 
<dt><b>--blob</b></dt> 
<dd>Run in blob mode, blocks become over sized spheres.</dd> 
<dt><b>--rotateSpeed <i>number</i></b></dt> 
<dd>Varries speed of world rotation.</dd> 
<dt><b>--follow</b></dt> 
<dd>Camera follows blocks as they fall instead of camera being semi static (stays with top block).</dd> 
<dt><b>--maxFalling <i>number</i></b></dt> 
<dd>Maximum number of objects created before recycling occurs.</dd> 
<dt><b>--resolution <i>number</i></b></dt> 
<dd>Resolution of tubes, disks and spheres.</dd> 
<dt><b>--maxColors <i>number</i></b></dt> 
<dd>Number of different colors available to falling objects.</dd> 
<dt><b>--dropSpeed <i>number</i></b></dt> 
<dd>Varries speed of falling objects.</dd> 
<dt><b>--override</b></dt> 
<dd>Overrides camera settings and provides a tunnel view.  </dd>
</dl> <h2>KEYS</h2>
<dl> 
<dt><b>a</b></dt> 
<dd>Increases viewing X coordinate.</dd> 
<dt><b>z</b></dt> 
<dd>Decreases viewing X coordinate.</dd> 
<dt><b>s</b></dt> 
<dd>Increases viewing Y coordinate.</dd> 
<dt><b>x</b></dt> 
<dd>Decreases viewing Y coordinate.</dd> 
<dt><b>d</b></dt> 
<dd>Increases viewing Z coordinate.</dd> 
<dt><b>c</b></dt> 
<dd>Decreases viewing Z coordinate.</dd> 
<dt><b>f</b></dt> 
<dd>Increases camera location X coordinate.</dd> 
<dt><b>v</b></dt> 
<dd>Decreases camera location X coordinate.</dd> 
<dt><b>g</b></dt> 
<dd>Increases camera location Y coordinate.</dd> 
<dt><b>b</b></dt> 
<dd>Decreases camera location Y coordinate.</dd> 
<dt><b>h</b></dt> 
<dd>Increases camera location Z coordinate.</dd> 
<dt><b>n</b></dt> 
<dd>Decreases camera location Z coordinate.</dd> 
<dt><b>r</b></dt> 
<dd>Increases world rotation.</dd> 
<dt><b>q</b></dt> 
<dd>quit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To see which block follow-mode is tracking, set the number of block colors to 1.</p>
<dl> 
<dt><b>topblock -follow -maxColors 1</b></dt> 

</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <br/> https://www.jumpstation.co.uk/xscreensaver/topblock/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006 by rednuht. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>rednuht &lt;topblock.xscreensaver@jumpstation.co.uk&gt;</p>
