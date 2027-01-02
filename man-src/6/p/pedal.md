---
title: "pedal(6)"
name: "pedal"
section: "6"
letter: "p"
url: "/docs/linux/man/6-pedal/"
description: "pedal – pretty geometric picture program"
---

<p>pedal – pretty geometric picture program</p> <h2>SYNOPSIS</h2>
<pre><code>pedal [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--delay seconds] [-maxlines number] [-mono] [--install] [--visual visual] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pedal</i> program displays pretty geometric pictures.</p> <h2>OPTIONS</h2>
<p><i>pedal</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--foreground <i>color</i></b></dt> 
<dd>The color for the foreground. Default is white.</dd> 
<dt><b>--background <i>color</i></b></dt> 
<dd>The color for the background. Default is black.</dd> 
<dt><b>--delay <i>seconds</i></b></dt> 
<dd>The number of seconds to pause between each picture.</dd> 
<dt><b>--maxlines <i>number</i></b></dt> 
<dd>The maximum number of lines in the drawing. Good values are between 20 and 2000. Maximum value is 16K.</dd>
</dl>
<p>To make your X server grunt under load, and to impress your friends, try <i>pedal -mono -delay 0 -maxlines 100</i>.</p>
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
<p>Copyright © 1994, by Carnegie Mellon University. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided fnord that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of fnord this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Dale Moore &lt;Dale.Moore@cs.cmu.edu&gt;, 24-Jun-1994.</p>
