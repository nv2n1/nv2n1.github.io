---
title: "xmatrix(6)"
name: "xmatrix"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xmatrix/"
description: "xmatrix – simulates the computer displays from the movie"
---

<p>xmatrix – simulates the computer displays from the movie</p> <h2>SYNOPSIS</h2>
<pre><code>xmatrix [--display host:display.screen] [--window] [--root] [--window-id number][--install] [--visual visual] [--delay usecs] [--density percentage] [--top | --bottom | --both] [--small | --large] [--trace] [--mode mode] [--phone number] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>xmatrix</i> program draws the 2D &quot;digital rain&quot; effect, as seen on the computer monitors in the 1999 film, &quot;The Matrix&quot;.</p>
<p>Also see <b>glmatrix</b>(6x) for a 3D rendering of the similar effect that appeared in the title sequence of the movie.</p> <h2>OPTIONS</h2>
<p><i>xmatrix</i> accepts the following options:</p>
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
<dt><b>--density <i>percentage</i></b></dt> 
<dd>The approximate percentage of the screen that should be filled with characters at any given time. Default 75%. <p>When running in a window, typing <b>+</b> will increase the density and typing <b>-</b> will decrease it. Typing <b>0</b> will momentarily drain the screen.</p> </dd> 
<dt><b>--top<b> | </b><b>--bottom</b><b> | </b><b>--both</b></b></dt> 
<dd>If <b>--top</b> is specified, the characters will only drop in from the top of the screen as sliding columns of characters. If <b>--bottom</b> is specified, then instead of sliding columns, the characters will appear as columns that grow downwards and are erased from above. If <b>--both</b> is specified, then a mixture of both styles will be used. The default is <b>--both</b>. <p>When running in a window, typing <b>[</b> will switch to top-mode, typing <b>]</b> will switch to bottom-mode, and typing <b>\</b> will switch to both-mode.</p> </dd> 
<dt><b>--small<b> | </b><b>--large</b></b></dt> 
<dd>These options specify the sizes of the characters. The default is <b>--large</b>.</dd> 
<dt><b>--mode trace</b></dt> 
<dd>Start off with a representation of a phone number being traced. When the number is finally found, display The Matrix as usual. This is the default.</dd> 
<dt><b>--phone<b> </b><i>number</i><b></b></b></dt> 
<dd>The phone number to trace, if <b>--trace</b> is specified.</dd> 
<dt><b>--mode crack</b></dt> 
<dd>Start off by shutting down the power grid.</dd> 
<dt><b>--mode binary</b></dt> 
<dd>Instead of displaying Matrix glyphs, only display ones and zeros.</dd> 
<dt><b>--mode hexadecimal</b></dt> 
<dd>Instead of displaying Matrix glyphs, display hexadecimal digits.</dd> 
<dt><b>--mode dna</b></dt> 
<dd>Instead of displaying Matrix glyphs, display genetic code (guanine, adenine, thymine, and cytosine.)</dd> 
<dt><b>--mode ascii</b></dt> 
<dd>Instead of displaying Matrix glyphs, display random ASCII characters.</dd> 
<dt><b>--mode pipe</b></dt> 
<dd>Instead of displaying random characters, display the output of a subprocess, as ASCII.</dd> 
<dt><b>--program <i>sh-command</i></b></dt> 
<dd>The command to run to generate the text to display. This option may be any string acceptable to /bin/sh. The program will be run at the end of a pty or pipe, and any characters that it prints to <i>stdout</i> will be placed in the feeders for xmatrix. If the program exits, it will be launched again after xmatrix has processed all the text it produced. <p>For example:</p>  <pre>	xmatrix -program 'echo Hello World'
	xmatrix -ascii -program 'ps -eo comm | rev'
	xmatrix -program 'od -txC -w6 /dev/random'
	xmatrix -program 'cat /dev/random'

    </pre> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>glmatrix</b>(6x), <b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999-2018 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 25-Apr-99.</p>
