---
title: "pacman(6)"
name: "pacman"
section: "6"
letter: "p"
url: "/docs/linux/man/6-pacman/"
description: "pacman – simulates a game of Pac-Man on a randomly-created level."
---

<p>pacman – simulates a game of Pac-Man on a randomly-created level.</p> <h2>SYNOPSIS</h2>
<pre><code>pacman [--display host:display.screen] [--window] [--root] [--window-id number] [--mono] [--install] [--visual visual] [--ncolors integer] [--delay microseconds] [--size pixels] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Simulates a game of Pac-Man on a randomly-created level.</p> <h2>OPTIONS</h2>
<p><i>pacman</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--mono</b></dt> 
<dd>If on a color display, pretend we're on a monochrome display.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--ncolors <i>integer</i></b></dt> 
<dd>How many colors should be used (if possible). Default 6.</dd> 
<dt><b>--size <i>integer</i></b></dt> 
<dd>How big to make Pac-Man and the ghosts. 0 means &quot;default.&quot;</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000 Edwin de Jong.</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.</p> <h2>AUTHOR</h2>
<p>Edwin de Jong &lt;mauddib@gmx.net&gt;.</p>
