---
title: "xscreensaver-gl-visual(1)"
name: "xscreensaver-gl-visual"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xscreensaver-gl-visual/"
description: "xscreensaver-gl-visual – figure out which X visual to use for GL programs"
---

<p>xscreensaver-gl-visual – figure out which X visual to use for GL programs</p> <h2>SYNOPSIS</h2>
<pre><code>xscreensaver-gl-visual [--display host:display.screen]</code></pre><h2>DESCRIPTION</h2>
<p>This program prints the ID of the visual that should be used for proper operation of OpenGL programs. This program only exists so that the <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1) daemon does not need to link against the OpenGL library.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host, display, and screen number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xdpyinfo/">xdpyinfo</a></b>(1), <b>xglinfo</b>(1), <b><a href="/docs/linux/man/1-glxinfo/">glxinfo</a></b>(1), <b>glxdpyinfo</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>xscreensaver-settings</b>(1), <b><a href="/docs/linux/man/1-xscreensaver-command/">xscreensaver-command</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p>
