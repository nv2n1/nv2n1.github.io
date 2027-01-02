---
title: "noseguy(6)"
name: "noseguy"
section: "6"
letter: "n"
url: "/docs/linux/man/6-noseguy/"
description: "noseguy – a little guy with a big nose wanders around being witty"
---

<p>noseguy – a little guy with a big nose wanders around being witty</p> <h2>SYNOPSIS</h2>
<pre><code>noseguy [--display host:display.screen] [--foreground color] [--background color] [--text-foreground color] [--text-background color] [--font font] [--window] [--root] [--window-id number] [--install] [--visual visual] [--mode mode] [--program program] [--filename file] [--text text] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>A little man with a big nose and a hat runs around spewing out messages to the screen. This code (and its bitmaps) were extracted from the <i>xnlock</i> program.</p> <h2>OPTIONS</h2>
<p><i>noseguy</i> accepts the following options:</p>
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
<dt><b>--font <i>font</i></b></dt> 
<dd>The font used for the messages.</dd> 
<dt><b>--program <i>program</i></b></dt> 
<dd>This program will be run periodically, and its output will be the text of the messages. Default: <p> <br/> xscreensaver-text --cols 40 | head -n15</p> <p>You can configure the text printed through the &quot;Advanced&quot; tab of <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1), or by editing your ~/.xscreensaver file.</p> </dd> 
<dt><b>--filename <i>file</i></b></dt> 
<dd>If <i>mode</i> is <i>file</i>, then the contents of this file will be used for all messages.</dd> 
<dt><b>--text <i>string</i></b></dt> 
<dd>If <i>mode</i> is <i>string</i>, then this text will be used for all messages.</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>xscreensaver-text</b>(6x), <b>xnlock</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1985, 1990 by Dan Heller &lt;argv@danheller.com&gt;.</p> <h2>AUTHOR</h2>
<p>Dan Heller &lt;argv@danheller.com&gt;, 1985.</p>
<p>Ability to run standalone or with <i>xscreensaver</i> added by Jamie Zawinski &lt;jwz@jwz.org&gt;, 13-aug-92.</p>
