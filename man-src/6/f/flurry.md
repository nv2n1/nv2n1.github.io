---
title: "flurry(6)"
name: "flurry"
section: "6"
letter: "f"
url: "/docs/linux/man/6-flurry/"
description: "flurry – a colorful particle system"
---

<p>flurry – a colorful particle system</p> <h2>SYNOPSIS</h2>
<pre><code>flurry [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--preset &lt;arg&gt;] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>This is a port of the OSX screensaver flurry.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--preset &lt;arg&gt;</b></dt> 
<dd>Select a preset (classic, fire, water, psychedelic, rgb, binary, random, insane) <p>(Insane will never be selected at random, because it requires lots of CPU/GPU power)</p>  </dd> 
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
<p>Copyright © 2002 by Calum Robinson. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>OSX screen saver by Calum Robinson &lt;calumr@mac.com&gt; <br/> XScreenSaver port by Tobias Sargeant &lt;tobias.sargeant@bigpond.com&gt;</p> <h2>POSTCARDS</h2>
<p>If you really like it, send me a postcard (after all, you're getting this for free!). Please check this address by downloading the latest version of Flurry just before you send me a postcard - I may have moved.</p>
<p>Calum Robinson</p>
<p>133 Sydenham Avenue</p>
<p>Belfast</p>
<p>Northern Ireland</p>
<p>BT4 2DQ</p>
