---
title: "unicrud(6)"
name: "unicrud"
section: "6"
letter: "u"
url: "/docs/linux/man/6-unicrud/"
description: "unicrud – Bounces a random Unicode character on the screen."
---

<p>unicrud – Bounces a random Unicode character on the screen.</p> <h2>SYNOPSIS</h2>
<pre><code>unicrud [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--speed number] [--block string] [--no-titles] [--no-wander] [--no-roll] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Chooses a random Unicode character and displays it full screen, along with some information about it.</p> <h2>OPTIONS</h2>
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
<dd>Per-frame delay, in microseconds. Default: 20000 (0.02 seconds).</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Animation speed. 2.0 means twice as fast, 0.5 means half as fast.</dd> 
<dt><b>--titles | --no-titles</b></dt> 
<dd>Whether to describe the character being shown. Default true.</dd> 
<dt><b>--wander | --no-wander</b></dt> 
<dd>Whether the object should wander around the screen.</dd> 
<dt><b>--roll | --no-roll</b></dt> 
<dd>Whether the object should rotate. Boolean.</dd> 
<dt><b>--block <i>string</i></b></dt> 
<dd>Which block or blocks of Unicode characters to display. Default: &quot;all&quot;. Use <i>--block help</i> to see the full list.</dd> 
<dt><b>--fps | --no-fps</b></dt> 
<dd>Whether to show a frames-per-second display at the bottom of the screen.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>https://en.wikipedia.org/wiki/Unicode, <br/> <b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
