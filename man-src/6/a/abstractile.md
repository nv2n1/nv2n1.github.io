---
title: "abstractile(6)"
name: "abstractile"
section: "6"
letter: "a"
url: "/docs/linux/man/6-abstractile/"
description: "abstractile – draw abstract mosaic patterns of interlocking tiles"
---

<p>abstractile – draw abstract mosaic patterns of interlocking tiles</p> <h2>SYNOPSIS</h2>
<pre><code>abstractile [--sleep seconds] [--speed int] [--tile tile_mode] [--visual visual] [--window] [--root] [--window-id number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>abstractile</i> program draws chaotic grids of randomly colored and shaped interlocking tiles.</p> <h2>OPTIONS</h2>
<p><i>abstractile</i> accepts the following options:</p>
<dl> 
<dt><b>--sleep <i>seconds</i></b></dt> 
<dd>Specify the number of seconds to sleep between screens (0-60).</dd> 
<dt><b>--speed <i>int</i></b></dt> 
<dd>A value between 0 and 5 used to specify the speed at which each screen is drawn.</dd> 
<dt><b>--tile <i>tile_mode</i></b></dt> 
<dd>The type of tile that is drawn on each screen. Legal values are <i>random</i>, <i>flat</i>, <i>thin</i>, <i>outline</i>, <i>block</i>, <i>neon</i>, and <i>tiled</i></dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd>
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
<p>Copyright © 2004 by Steve Sundstrom. Based on examples from the hacks directory of xscreensaver, Copyright (c) 1997, 1998, 2002 Jamie Zawinski &lt;jwz@jwz.org&gt;</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.</p> <h2>AUTHOR</h2>
<p>Steve Sundstrom</p>
