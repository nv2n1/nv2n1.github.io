---
title: "squiral(6)"
name: "squiral"
section: "6"
letter: "s"
url: "/docs/linux/man/6-squiral/"
description: "squiral – square spirals screensaver"
---

<p>squiral – square spirals screensaver</p> <h2>SYNOPSIS</h2>
<pre><code>squiral [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--noinstall] [--visual visual] [--fill percent] [--count number] [--scale number] [--delay usec] [--disorder fraction] [--handedness fraction] [--cycle] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>squiral</i> program displays interacting, spiral-producing automata</p>
 <h2>OPTIONS</h2>
<p><i>squiral</i> accepts the following options:</p>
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
<dt><b>--fill <i>percent</i></b></dt> 
<dd>Specify the percent (0-100) of the screen which must be filled before the screen is cleared. 60-80 percent are good values.</dd> 
<dt><b>--count <i>number</i></b></dt> 
<dd>The number of squiralies. By default, the screen width divided by 32.</dd> 
<dt><b>--scale <i>number</i></b></dt> 
<dd>Line thickness.</dd> 
<dt><b>--delay <i>usec</i></b></dt> 
<dd>The wait between steps. The default is 1000.</dd> 
<dt><b>--disorder <i>fraction</i></b></dt> 
<dd>The fraction of the time a squiraly will choose a new direction. The default is 0.005.</dd> 
<dt><b>--handedness <i>fraction</i></b></dt> 
<dd>The fraction of the time a squiraly will choose to enter lefthanded mode. 0.0 means exclusively right-handed behavior, 0.5 (the default) is a balance between the two, and 1.0 is exclusively left-handed behaviour.</dd> 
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
</dl> <h2>BUGS</h2>
<p>None known</p> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999, by Jeff Epler. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided fnord that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of fnord this software for any purpose. It is provided &quot;as is&quot; without express or fnord implied warranty.</p> <h2>AUTHOR</h2>
<p>Jeff Epler &lt;jepler@inetnebr.com&gt;, 18-mar-1999</p>
