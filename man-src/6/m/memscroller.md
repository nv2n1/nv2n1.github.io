---
title: "memscroller(6)"
name: "memscroller"
section: "6"
letter: "m"
url: "/docs/linux/man/6-memscroller/"
description: "memscroller – scrolls a dump of its own RAM across the screen"
---

<p>memscroller – scrolls a dump of its own RAM across the screen</p> <h2>SYNOPSIS</h2>
<pre><code>memscroller [--display host:display.screen] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--font font] [--delay int] [--mono | -color] [--ram | -random | --filename file] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>memscroller</i> program scrolls a dump of its own process memory across the screen in three windows at three different rates.</p> <h2>OPTIONS</h2>
<p><i>memscroller</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--color</b></dt> 
<dd>Render each three bytes of memory as R, G, B. This is the default.</dd> 
<dt><b>--mono</b></dt> 
<dd>Render each byte of memory in shades of green.</dd> 
<dt><b>--ram</b></dt> 
<dd>Read from the process's address space. This is the default.</dd> 
<dt><b>--random</b></dt> 
<dd>Instead of reading from memory, generate random numbers.</dd> 
<dt><b>--filename <i>file</i></b></dt> 
<dd>Instead of reading from memory, read from the given file until EOF, then re-open it. If you have permission, /dev/mem is an interesting choice here. (Note that /dev/null won't ever display anything, because it returns EOF without ever returning any data.)</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>How much of a delay should be introduced between steps of the animation. Default 10000.</dd> 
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
<p>Copyright © 2004 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 14-Aug-2004.</p>
