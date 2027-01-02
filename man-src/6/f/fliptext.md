---
title: "fliptext(6)"
name: "fliptext"
section: "6"
letter: "f"
url: "/docs/linux/man/6-fliptext/"
description: "fliptext – draws pages of text whose lines transparently flip around"
---

<p>fliptext – draws pages of text whose lines transparently flip around</p> <h2>SYNOPSIS</h2>
<pre><code>fliptext [--display host:display.screen] [--window] [--root] [--window-id number] [--visual visual] [--delay microseconds] [--program command] [--size integer ] [--columns integer] [--left | --center | --right] [--lines integer] [--speed float] [--delay usecs] [--font xlfd] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>fliptext</i> program runs another program to generate a stream of text, then animates the lines of that text transparently flipping in and out in 3D.</p> <h2>OPTIONS</h2>
<p><i>fliptext</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i><i></i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--program <i>sh-command</i></b></dt> 
<dd>This program will be run periodically, and its output will be the text that is displayed. Default <i>xscreensaver-text</i>. <p>You can configure the text printed through the &quot;Advanced&quot; tab of <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1), or by editing your ~/.xscreensaver file.</p> </dd> 
<dt><b>--size <i>integer</i></b></dt> 
<dd>How large a font to use, in points. (Well, in some arbitrary unit we're calling &quot;points&quot; for the sake of argument.) Default: 20.</dd> 
<dt><b>--columns <i>integer</i></b></dt> 
<dd>At (approximately) what column to wrap lines. Default 80. Wrapping is done by pixels, not characters, and lines will always wrap at the edge of the screen regardless.</dd> 
<dt><b>--left | --center | --right</b></dt> 
<dd>Whether to align the text flush left, centered, or flush right. The default is to choose randomly each time a new screen of text is displayed.</dd> 
<dt><b>--lines <i>integer</i></b></dt> 
<dd>How many lines of text should be shown at once. Default 8.</dd> 
<dt><b>--speed <i>ratio</i></b></dt> 
<dd>Change the animation speed; 0.5 to go half as fast, 2.0 to go twice as fast.</dd> 
<dt><b>--delay <i>usecs</i></b></dt> 
<dd>The delay between frames of the animation; default is 10000 (1/10th second.)</dd> 
<dt><b>--font <i>font-name</i></b></dt> 
<dd>The name of the font to use. For best effect, this should be a large font (at least 36 points.) The bigger the font, the better looking the characters will be. Note that the size of this font affects only the clarity of the characters, not their size on the screen: for that, use the <i>--size</i> or <i>--columns</i> options. <p>Default: -*-utopia-bold-r-normal-*-*-720-*-*-*-*-iso8859-1</p> </dd> 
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
<p><b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>xscreensaver-text</b>(6x), <b><a href="/docs/linux/man/1-fortune/">fortune</a></b>(1), <b>phosphor</b>(6x), <b>apple2</b>(6x), <b>fontglide</b>(6x), <b>ljlatest</b>(6x), <b>dadadodo</b>(1), <b>webcollage</b>(6x), <b>driftnet</b>(1) <b>EtherPEG</b>, <b>EtherPeek</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;</p>
