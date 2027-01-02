---
title: "pyro(6)"
name: "pyro"
section: "6"
letter: "p"
url: "/docs/linux/man/6-pyro/"
description: "pyro – simulate fireworks"
---

<p>pyro – simulate fireworks</p> <h2>SYNOPSIS</h2>
<pre><code>pyro [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--count integer] [--frequency integer] [--scatter integer] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pyro</i> program simulates fireworks, in a way similar to a Macintosh program of the same name.</p> <h2>OPTIONS</h2>
<p><i>pyro</i> accepts the following options:</p>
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
<dt><b>--count <i>integer</i></b></dt> 
<dd>How many particles should be allowed on the screen at once. Default 600.</dd> 
<dt><b>--frequency <i>integer</i></b></dt> 
<dd>How often new missiles should launch. Default 30.</dd> 
<dt><b>--scatter <i>integer</i></b></dt> 
<dd>How many particles should appear when a missile explodes. Default 100. The actual number used is between <i>N</i> and <i>N+(N/2)</i>.</dd> 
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
<p>Copyright © 1992 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 13-aug-92.</p>
