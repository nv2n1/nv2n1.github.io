---
title: "glschool(6)"
name: "glschool"
section: "6"
letter: "g"
url: "/docs/linux/man/6-glschool/"
description: "glschool – a 3D schooling simulation"
---

<p>glschool – a 3D schooling simulation</p> <h2>SYNOPSIS</h2>
<pre><code>glschool [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--wireframe] [--fps] [--delay number] [--nfish number] [--maxvel number] [--minvel number] [--acclimit number] [--avoidfact number] [--matchfact number] [--centerfact number] [--targetfact number] [--minradius number] [--momentum number] [--distexp number] [--goalchgf number] [--fog] [--drawgoal] [--drawbbox]</code></pre><h2>DESCRIPTION</h2>
<p>Uses the Craig Reynolds <i>Boids</i> algorithm to simulate a 3D school of fish. This is a lightly modified version of the algorithm that supports goal attraction.</p>
<p>Many different behaviors are possible by tweaking the parameters. No sanity checking is performed on the command line params, so if you want to use negative accelerations or minimum velocity that is larger than maximum velocity or that sort of thing, the simulation will try to digest it.</p>
<p>It looks best with the highest number of fish that will give you an FPS of &gt; 25 or so.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 20000 (0.020 seconds.).</dd> 
<dt><b>--wireframe | --no-wireframe</b></dt> 
<dd>Render in wireframe instead of solid.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd> 
<dt><b>--fog | --no-fog</b></dt> 
<dd>Whether to show foggy (cloudy) water.</dd> 
<dt><b>--drawgoal | --no-drawgoal</b></dt> 
<dd>Whether to show the school's attraction goal.</dd> 
<dt><b>--drawbbox | --no-drawbbox</b></dt> 
<dd>Whether to show the bounding box.</dd> 
<dt><b>--fog | --no-fog</b></dt> 
<dd>Whether to show foggy (cloudy) water.</dd> 
<dt><b>--nfish <i>number</i></b></dt> 
<dd>Number of fish. Defaults to 100</dd> 
<dt><b>--acclimit <i>number</i></b></dt> 
<dd>Acceleration limit. Defaults to 8.0</dd> 
<dt><b>--minvel <i>number</i></b></dt> 
<dd>Minimum velocity. Defaults to 1.0</dd> 
<dt><b>--maxvel <i>number</i></b></dt> 
<dd>Minimum velocity. Defaults to 7.0</dd> 
<dt><b>--goalchgf <i>number</i></b></dt> 
<dd>Goal change frequency. Defaults to 50 (frames)</dd> 
<dt><b>--avoidfact <i>number</i></b></dt> 
<dd>Avoidance acceleration factor. Defaults to 1.5</dd> 
<dt><b>--matchfact <i>number</i></b></dt> 
<dd>Match avg velocity acceleration factor. Defaults to 0.15</dd> 
<dt><b>--centerfact <i>number</i></b></dt> 
<dd>School centering acceleration factor. Defaults to 0.1</dd> 
<dt><b>--targetfact <i>number</i></b></dt> 
<dd>Target attraction acceleration factor. Defaults to 80</dd> 
<dt><b>--distexp <i>number</i></b></dt> 
<dd>Distance weighting exponent. Defaults to 2.2</dd> 
<dt><b>--momentum <i>number</i></b></dt> 
<dd>Momentum. Defaults to 0.9</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <br/> https://www.red3d.com/cwr/boids</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2006 by David C. Lambert. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>David C. Lambert</p>
