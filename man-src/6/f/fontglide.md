---
title: "fontglide(6)"
name: "fontglide"
section: "6"
letter: "f"
url: "/docs/linux/man/6-fontglide/"
description: "fontglide – characters float onto the screen to form words"
---

<p>fontglide – characters float onto the screen to form words</p> <h2>SYNOPSIS</h2>
<pre><code>fontglide [--display host:display.screen] [--window] [--root] [--window-id number][--install] [--visual visual] [--delay usecs] [--scroll] [--page] [--random] [--speed float] [--linger float] [--program sh-command] [--font font-name] [--bw int] [--trails] [--db] [--debug] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>fontglide</i> program reads text from a subprocess and puts it on the screen using large characters that glide in from the edges, assemble, then disperse. Alternately, it can simply scroll whole sentences from right to left.</p> <h2>OPTIONS</h2>
<p><i>fontglide</i> accepts the following options:</p>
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
<dt><b>--delay <i>usecs</i></b></dt> 
<dd>The delay between steps of the animation, in microseconds: default 10000.</dd> 
<dt><b>--page</b></dt> 
<dd>With this option, a page full of text will glide in, and disperse.</dd> 
<dt><b>--scroll</b></dt> 
<dd>With this option, sentences will scroll by from right to left.</dd> 
<dt><b>--random</b></dt> 
<dd>The default is to pick randomly between <i>--page</i> and <i>--scroll</i>.</dd> 
<dt><b>--speed <i>float</i></b></dt> 
<dd>How fast to animate; 2 means twice as fast, 0.5 means half as fast. Default 1.0.</dd> 
<dt><b>--linger <i>float</i></b></dt> 
<dd>How long to leave the assembled text on the screen in <i>--page</i> mode; 2 means twice as long, 0.5 means half as long. Default 1.0. (The more words there are on the screen, the longer it lingers.)</dd> 
<dt><b>--program <i>sh-command</i></b></dt> 
<dd>The command to run to generate the text to display. This option may be any string acceptable to /bin/sh. The program will be run at the end of a pipe, and any words that it prints to <i>stdout</i> will end up on the window. (Whitespace and line breaks are ignored.) If the program exits, it will be launched again after we have processed all the text it produced. Default: <b>xscreensaver-text</b>(6x).</dd> 
<dt><b>--font<i> </i><i>string</i><i></i></b></dt> 
<dd>The base font pattern to use when loading fonts. The default is to search for any Latin1 scalable proportional fonts on the system. Once a base font is selected, it will be loaded in a random size.</dd> 
<dt><b>--bw <i>int</i></b></dt> 
<dd>How thick an outline to draw around the characters. Default 2 pixels.</dd> 
<dt><b>--trails<i></i></b></dt> 
<dd>Leave &quot;vapor trails&quot; behind the moving text. Default off.</dd> 
<dt><b>--no-db<i></i></b></dt> 
<dd>Turn off double-buffering. It may be faster, but will flicker.</dd> 
<dt><b>--debug<i></i></b></dt> 
<dd>Draw some boxes showing character metrics, and print the name of the current font to stderr.</dd> 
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
<p><b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>xscreensaver-text</b>(6x), <b><a href="/docs/linux/man/1-fortune/">fortune</a></b>(1), <b>phosphor</b>(6x), <b>apple2</b>(6x), <b>starwars</b>(6x), <b>ljlatest</b>(6x), <b>dadadodo</b>(1), <b>webcollage</b>(6x), <b>driftnet</b>(1) <b>EtherPEG</b>, <b>EtherPeek</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 15-Sep-2003.</p>
