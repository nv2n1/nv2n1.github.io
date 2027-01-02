---
title: "lcdscrub(6)"
name: "lcdscrub"
section: "6"
letter: "l"
url: "/docs/linux/man/6-lcdscrub/"
description: "lcdscrub – attempt to repair burn-in on LCD screens"
---

<p>lcdscrub – attempt to repair burn-in on LCD screens</p> <h2>SYNOPSIS</h2>
<pre><code>lcdscrub [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--spread number] [--cycles number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>This screen saver is not meant to look pretty, but rather, to repair burn-in on LCD monitors.</p>
<p>Believe it or not, screen burn is not a thing of the past. It can happen to LCD screens pretty easily, even in this modern age. However, leaving the screen on and displaying high contrast images can often repair the damage. That's what this screen saver does.</p> <h2>OPTIONS</h2>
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
<dd>Per-frame delay, in microseconds. Default: 1000000 (1 second.).</dd> 
<dt><b>--spread <i>number</i></b></dt> 
<dd>Distance between lines. Default 8.</dd> 
<dt><b>--cycles <i>number</i></b></dt> 
<dd>Steps before switching display mode. Default 60.</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <br/> https://support.apple.com/de-at/HT2387 <br/> https://web.archive.org/web/20080207220955/http%3A//toastycode.com/blog/2008/02/05/lcd-scrub/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Inspired by the like-named program by Daniel Sandler.</p>
<p>Written by Jamie Zawinski.</p>
