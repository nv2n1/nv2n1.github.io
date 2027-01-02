---
title: "winduprobot(6)"
name: "winduprobot"
section: "6"
letter: "w"
url: "/docs/linux/man/6-winduprobot/"
description: "winduprobot – screen saver."
---

<p>winduprobot – screen saver.</p> <h2>SYNOPSIS</h2>
<pre><code>winduprobot [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--delay number] [--count number] [--speed ratio] [--size ratio] [--opacity ratio] [--talk ratio] [--no-texture] [--no-fade] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>A swarm of wind-up toy robots wander around the table-top, bumping into each other. Each robot contains a mechanically accurate gear system inside, which you can see when the robot's shell occasionally fades to transparency.</p> <h2>OPTIONS</h2>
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
<dt><b>--count <i>number</i></b></dt> 
<dd>Number of robots. 1 - 100. Default: 25.</dd> 
<dt><b>--speed <i>ratio</i></b></dt> 
<dd>Animation speed. 2.0 means twice as fast, 0.5 means half as fast.</dd> 
<dt><b>--size <i>ratio</i></b></dt> 
<dd>Robot size. 2.0 means twice as big, 0.5 means half as big.</dd> 
<dt><b>--opacity <i>ratio</i></b></dt> 
<dd>Robot skin transparency. 0.0 - 1.0. Default: 1.0.</dd> 
<dt><b>--talk <i>ratio</i></b></dt> 
<dd>How often to occasionally pop up a word bubble with random text in it. 0.0 means never. 1.0 means often.</dd> 
<dt><b>--texture | --no-texture</b></dt> 
<dd>Whether the robot's surface should be reflective chrome.</dd> 
<dt><b>--fade | --no-fade</b></dt> 
<dd>Whether to sometimes fade the robot's opacity to show the inner mechanism.</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1) <b>xscreensaver-text</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2014 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski.</p>
