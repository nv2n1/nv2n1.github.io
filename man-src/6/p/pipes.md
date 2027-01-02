---
title: "pipes(6)"
name: "pipes"
section: "6"
letter: "p"
url: "/docs/linux/man/6-pipes/"
description: "pipes – fill the screen with a plumbing system."
---

<p>pipes – fill the screen with a plumbing system.</p> <h2>SYNOPSIS</h2>
<pre><code>pipes [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [-count 0] [-count 1] [-cycles number] [-size number] [-factory number] [-delay number] [-no-fisheye] [-tightturns] [-db] [-fps]</code></pre><h2>DESCRIPTION</h2>
<p>If you've ever been in the same room as a Windows NT machine, you've probably seen this GL hack. It fills the screen with a plumbing system.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--count 0</b></dt> 
<dd>Curved Pipes.</dd> 
<dt><b>--count 1</b></dt> 
<dd>Ball Joints.</dd> 
<dt><b>--cycles <i>number</i></b></dt> 
<dd>Number of pipe systems to draw at once. Default: 5.</dd> 
<dt><b>--size <i>number</i></b></dt> 
<dd>Length of each pipe system. Default: 500.</dd> 
<dt><b>--factory <i>number</i></b></dt> 
<dd>How much gadgetry to create; Useful range is 0-10. Default: 2.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>How long (in microseconds) to sleep between frames. Default: 10000.</dd> 
<dt><b>--fisheye | --no-fisheye</b></dt> 
<dd>Whether to use a fisheye lens.</dd> 
<dt><b>--tightturns | --no-tightturns</b></dt> 
<dd>Whether to allow tight turns.</dd> 
<dt><b>--db | --no-db</b></dt> 
<dd>Whether to double-buffer.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd>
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
<p>Copyright © 2002 by Marcelo Vianna. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Marcelo Vianna.</p>
