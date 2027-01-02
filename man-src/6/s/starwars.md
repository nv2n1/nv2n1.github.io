---
title: "starwars(6)"
name: "starwars"
section: "6"
letter: "s"
url: "/docs/linux/man/6-starwars/"
description: "starwars – draws a perspective text crawl, like at the beginning of the movie"
---

<p>starwars – draws a perspective text crawl, like at the beginning of the movie</p> <h2>SYNOPSIS</h2>
<pre><code>starwars [--display host:display.screen] [--window] [--root] [--window-id number] [--visual visual] [--delay microseconds] [--program command] [--size integer ] [--columns integer] [--wrap | --no-wrap] [--left | --center | --right] [--lines integer] [--spin float] [--steps integer] [--delay usecs] [--font xlfd] [--no-textures] [--no-smooth] [--no-thick] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>starwars</i> program runs another program to generate a stream of text, then animates that text receeding into the background at an angle, in front of a star field.</p> <h2>OPTIONS</h2>
<p><i>starwars</i> accepts the following options:</p>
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
<dd>The command to run to generate the text to display. This option may be any string acceptable to /bin/sh. The program will be run at the end of a pipe, and any characters that it prints to <i>stdout</i> will be printed on the starwars window. If the program exits, it will be launched again after we have processed all the text it produced. <p>Note that starwars is <i>not</i> a terminal emulator: programs that try to directly address the screen will not do what you might expect. This program merely draws the characters on the screen left to right, top to bottom, in perspective. Lines (may) wrap when they reach the right edge.</p> <p>In other words, programs like <b><a href="/docs/linux/man/1-fortune/">fortune</a></b>(1) will work, but programs like <b><a href="/docs/linux/man/1-top/">top</a></b>(1) won't.</p> <p>Some examples:</p> <pre>	starwars -program 'cat /usr/src/linux*/README'
	starwars -columns 30 -program 'ping www.starwars.com'
	starwars -left -no-wrap -program 'ps -auxwwf'
	starwars -left -no-wrap -columns 45 -program 'top -bn1'
	starwars -left -columns 40 -program 'od -txC /dev/urandom'
	starwars -font fixed -program 'od -txC /dev/urandom'

    </pre> </dd> 
<dt><b>--size <i>integer</i></b></dt> 
<dd>How large a font to use, in points. (Well, in some arbitrary unit we're calling &quot;points&quot; for the sake of argument.) Default: 24.</dd> 
<dt><b>--columns <i>integer</i></b></dt> 
<dd>How many columns of text should be visible on the bottom line of the screen. Default: 60. <p>Only one of <i>--columns</i> and <i>--size</i> may be specified; if both are specified, <i>--columns</i> takes priority.</p> </dd> 
<dt><b>--wrap</b></dt> 
<dd>Word-wrap lines when they reach the rightmost column. This is the default.</dd> 
<dt><b>--no-wrap</b></dt> 
<dd>Do not word-wrap: just let the lines go off the right side of the screen.</dd> 
<dt><b>--left | --center | --right</b></dt> 
<dd>Whether to align the text flush left, centered, or flush right. The default is centered.</dd> 
<dt><b>--lines <i>integer</i></b></dt> 
<dd>How many lines should be allowed to be on the screen before they fall off the end. The default is 125.</dd> 
<dt><b>--spin <i>float</i></b></dt> 
<dd>The star field on the background slowly rotates. This is how fast. The default is 0.03.</dd> 
<dt><b>--steps <i>integer</i></b></dt> 
<dd>How many steps should be used to scroll a single line. The default is 35. If the animation looks jerky to you, increase this number.</dd> 
<dt><b>--delay <i>usecs</i></b></dt> 
<dd>The delay between steps of the animation; default is 40000 (1/25th second.)</dd> 
<dt><b>--font <i>font-name</i></b></dt> 
<dd>The name of the font to use. For best effect, this should be a large font (at least 36 points.) The bigger the font, the better looking the characters will be. Note that the size of this font affects only the clarity of the characters, not their size on the screen: for that, use the <i>--size</i> or <i>--columns</i> options. <p>Default: -*-utopia-bold-r-normal-*-*-720-*-*-*-*-iso8859-1</p> </dd> 
<dt><b>--no-textures</b></dt> 
<dd>Instead of texture-mapping a real font to render the text, use a built-in font composed of line segments. On graphics cards without texture support, the line-segment font will have much better performance.</dd> 
<dt><b>--no-smooth</b></dt> 
<dd>When using the line-segment font, turn off anti-aliasing of the lines used to draw the font. This will make the text blockier, but may improve performance.</dd> 
<dt><b>--no-thick</b></dt> 
<dd>When using the line-segment font, turn off use of thick lines for the characters that are close to the foreground. This will make the text appear unnaturally skinny, but may improve performance.</dd> 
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
<p>Copyright © 1998-2005 by Jamie Zawinski and Claudio Matsuoka. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt; and Claudio Matauoka &lt;claudio@helllabs.org&gt;</p>
