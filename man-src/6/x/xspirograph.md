---
title: "xspirograph(6)"
name: "xspirograph"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xspirograph/"
description: "xspirograph – simulates the rotation of a disk inside a circular rim"
---

<p>xspirograph – simulates the rotation of a disk inside a circular rim</p> <h2>SYNOPSIS</h2>
<pre><code>xspirograph [--display host:display.screen] [--window] [--root] [--window-id number][--install] [--visual visual] [--delay seconds] [--subdelay useconds] [--layers integer] [--alwaysfinish] [--noalwaysfinish] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p><i>xspirograph</i> draws patterns such as those made by a spirograph, that is, the curve traced by a point on a circular disk rotating on the inside of a hollow circular rim.</p> <h2>OPTIONS</h2>
<p><i>xspirograph</i> accepts the following options:</p>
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
<dt><b>--delay <i>secs</i></b></dt> 
<dd>The delay between finishing one draw and starting the next. Default: 5 seconds.</dd> 
<dt><b>--subdelay <i>usec</i></b></dt> 
<dd>The time to delay between each hundred line draws. Use this if you want to see the pattern form. Default: 0.</dd> 
<dt><b>--alwaysfinish<i> </i><b>--noalwaysfinish</b><i></i></b></dt> 
<dd>If you want each pattern to draw until it is done, specify the first. Otherwise, they will stop after a set number of iterations. Default: no.</dd> 
<dt><b>--layers <i>integer</i></b></dt> 
<dd>Number of pairs of patterns to draw between each erase.  </dd>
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
<p>Copyright © 2000 by Rohit Singh &lt;rohit_singh@hotmail.com&gt; Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p>
<p>Modified by Matthew Strait &lt;straitm@mathcs.carleton.edu&gt; Dec 2001.</p>
