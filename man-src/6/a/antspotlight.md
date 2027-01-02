---
title: "antspotlight(6)"
name: "antspotlight"
section: "6"
letter: "a"
url: "/docs/linux/man/6-antspotlight/"
description: "antspotlight – ant spotlight screenhack"
---

<p>antspotlight – ant spotlight screenhack</p> <h2>SYNOPSIS</h2>
<pre><code>antspotlight [--display host:display.screen] [--window] [--root] [--window-id number][--install] [--visual visual] [--delay microseconds] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>antspotlight</i> code displays a single ant spotting out a screenshot.</p> <h2>OPTIONS</h2>
<p><i>antspotlight</i> accepts the following options:</p>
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
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>Per-frame delay.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1) <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1), <b>xscreensaver-getimage</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 by Blair Tennessy. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Blair Tennessy &lt;tennessb@unbc.ca&gt;, 20-July-2003.</p>
