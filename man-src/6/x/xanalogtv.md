---
title: "xanalogtv(6)"
name: "xanalogtv"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xanalogtv/"
description: "xanalogtv – Simulate reception on an old analog TV set"
---

<p>xanalogtv – Simulate reception on an old analog TV set</p> <h2>SYNOPSIS</h2>
<pre><code>xanalogtv [--display host:display.screen] [--window] [--root] [--window-id number][--install] [--visual visual] [--cycle] [--no-cycle] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p><i>xanalogtv</i> shows a simulation of an old TV set showing test patterns and any other images you have provided. It reproduces a wide range of TV reception bummage: snow, bloom, ghosting, and loss of vertical and horizontal sync. It also simulates the TV warming up. It will cycle through 12 channels, some with images you give it, and some with color bars or nothing but static.</p>
<p>The images that it uses will be grabbed from the portion of the screen underlying the window, or from the system's video input, or from a random file on disk, as indicated by the <i>grabDesktopImages</i>, <i>grabVideoFrames</i>, and <i>chooseRandomImages</i> options in the <i>~/.xscreensaver</i> file; see <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1) for more details. It looks best with a video input or your digital photo collection.</p> <h2>OPTIONS</h2>
<p><i>xanalogtv</i> accepts the following options:</p>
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
</dl> <h2>X RESOURCES</h2>
<p>Notable X resources supported include the following which correspond to standard TV controls: <b>analogTVTint</b>, <b>analogTVColor</b>, <b>analogTVBrightness</b>, and <b>analogTVContrast</b>. They range from 0 to 100, except for tint which is an angle between -180 and +180.</p>
 <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b>xteevee</b>(6x), <b>apple2</b>(6x), <b>bsod</b>(6x), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1), <b>xscreensaver-getimage</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 by Trevor Blackwell. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Trevor Blackwell &lt;tlb@tlb.org&gt;</p>
