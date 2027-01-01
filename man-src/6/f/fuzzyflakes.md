---
title: "fuzzyflakes(6)"
name: "fuzzyflakes"
section: "6"
letter: "f"
url: "/docs/linux/man/6-fuzzyflakes/"
description: "fuzzyflakes – falling snowflakes/flower shapes"
---

<p>fuzzyflakes – falling snowflakes/flower shapes</p> <h2>SYNOPSIS</h2>
<pre><code>fuzzyflakes [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--mono] [--install] [--visual visual] [--delay usecs] [--speed int] [--arms int] [--thickness int] [--bthickness int] [--radius int] [--layers int] [--density int] [--no-db] (-color string) (-random-colors) [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>fuzzyflakes</i> program draws falling pastel colored snowflake/flower shapes. Inspired by the credits of the anime &quot;Azumanga Daioh&quot;.</p> <h2>OPTIONS</h2>
<p><i>fuzzyflakes</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--mono</b></dt> 
<dd>If on a color display, pretend we're on a monochrome display.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--delay <i>usecs</i></b></dt> 
<dd>The delay between steps of the animation, in microseconds. Default: 250000.</dd> 
<dt><b>--speed <i>int</i></b></dt> 
<dd>How fast, 1-50. Default 10.</dd> 
<dt><b>--arms <i>int</i></b></dt> 
<dd>How many arms on the flakes; default 5.</dd> 
<dt><b>--thickness <i>int</i></b></dt> 
<dd>How thick to make the lines; default 10 pixels.</dd> 
<dt><b>--bthickness <i>int</i></b></dt> 
<dd>How thick to make the borders; default 3 pixels.</dd> 
<dt><b>--radius <i>int</i></b></dt> 
<dd>Radius of the objects; default 20 pixels.</dd> 
<dt><b>--layers <i>int</i></b></dt> 
<dd>How many layers of objects; default 3.</dd> 
<dt><b>--density <i>int</i></b></dt> 
<dd>Default 5.</dd> 
<dt><b>--no-db</b></dt> 
<dd>Disable double-buffering.</dd> 
<dt><b>--color <i>string</i></b></dt> 
<dd>The base color for the color scheme. Typed as a hexadecimal triplet with or with out the leading #. ie. fa4563 &amp; #43cd12 are both acceptable. If the saturation of you color is too low (&lt;0.03) the random color generator will kick in. The default color is #efbea5</dd> 
<dt><b>--random-colors</b></dt> 
<dd>This enables the random color generation. It is disabled by default. It overrides anything from -color</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004 Barry Dmytro. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Barry Dmytro &lt;badcherry@mailc.net&gt;</p> <h2>CREDITS</h2>
<p>The color generation algorithm was borrowed from a friend &lt;ZoeB&gt; from #vegans@irc.blitzed.org. Her site was [REDACTED]. To see her original code in action visit her site.</p>
