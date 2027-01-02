---
title: "gltext(6)"
name: "gltext"
section: "6"
letter: "g"
url: "/docs/linux/man/6-gltext/"
description: "gltext – draws text spinning around in 3D"
---

<p>gltext – draws text spinning around in 3D</p> <h2>SYNOPSIS</h2>
<pre><code>gltext [--display host:display.screen] [--window] [--root] [--window-id number] [--visual visual] [--delay microseconds] [--text string] [--program command] [--wander] [--no-wander] [--spin axes] [--no-spin] [--front] [--no-front] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>gltext</i> program draws some text spinning around in 3D, using a font that appears to be made of solid tubes.</p> <h2>OPTIONS</h2>
<p><i>gltext</i> accepts the following options:</p>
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
<dt><b>--text <i>string</i></b></dt> 
<dd>The text to display. This may contain newlines, but it shouldn't be very long. The default is to display the machine name and OS version. <p>This may also be a format string acceptable to <b><a href="/docs/linux/man/1-date/">date</a></b>(1) and <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3)<b>,</b> in which case, it will be updated once a second. So to make this program display a spinning digital clock, you could do this:</p> <pre>	gltext -text &quot;%A%n%d %b %Y%n%l:%M:%S %p&quot;

    </pre> To include a literal `%', you must double it: `%%'. <p>See the man page for <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) for more details.</p> </dd> 
<dt><b>--program <i>command</i></b></dt> 
<dd>The given program is run, and its output is displayed. If specified, this overrides <i>--text</i>. The output of this program will be repeatedely displayed, with new pages of text shifting in every few seconds. Lines should be relatively short. You might try: <pre>	-program 'xscreensaver-text --cols 20'

    </pre> </dd> 
<dt><b>--maxlines</b></dt> 
<dd>Set the number of lines of text to display. By default, <i>gltext</i> will print 8 lines of text at a time. Use this option to increase or decrease that number. Be aware that <i>gltext</i> is designed to work with a fairly small amount of text, so setting this value too high might result in slow performance or strange behaviour stemming from buffer overflows. Increase at your own risk.</dd> 
<dt><b>--mono</b></dt> 
<dd>Display the text in a monospace font. Default is a variable-width font.</dd> 
<dt><b>--no-mono</b></dt> 
<dd>Display the text in a variable-width font. This is the default.</dd> 
<dt><b>--wander</b></dt> 
<dd>Move the text around the screen. This is the default.</dd> 
<dt><b>--no-wander</b></dt> 
<dd>Keep the text centered on the screen.</dd> 
<dt><b>--wander-speed</b></dt> 
<dd>Sets the speed at which the text wanders around. Default is 0.02.</dd> 
<dt><b>--spin</b></dt> 
<dd>Which axes around which the text should spin. The default is &quot;XYZ&quot;, meaning rotate it freely in space. &quot;<b>--spin Z</b>&quot; would rotate the text in the plane of the screen while not rotating it into or out of the screen; etc.</dd> 
<dt><b>--no-spin</b></dt> 
<dd>Don't spin the text at all: the same as <b>--spin &quot;&quot;</b>.</dd> 
<dt><b>--front</b></dt> 
<dd>When spinning, never spin all the way around or upside down: always face mostly forward so that the text is easily readable.</dd> 
<dt><b>--no-front</b></dt> 
<dd>Allow spins to go all the way around or upside down. This is the default.</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Render in wireframe instead of solid.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd> 
<dt><b>--scale</b></dt> 
<dd>Sets the scale at which the text is rendered. Bigger values will result in bigger text; smaller values will result in smaller text. The default value is 0.01.</dd>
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
<p>Copyright © 2001-2014 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;</p>
