---
title: "kaleidescope(6)"
name: "kaleidescope"
section: "6"
letter: "k"
url: "/docs/linux/man/6-kaleidescope/"
description: "Kaleidescope – rotating line segments"
---

<p>Kaleidescope – rotating line segments</p> <h2>SYNOPSIS</h2>
<pre><code>kaleidescope [--display host:display.screen] [--foreground color] [--background color] [--window] [--root] [--window-id number][--install] [--visual visual] [--color_mode mono | nice | greedy] [-nsegments int] [--ntrails int] [--local_rotation int] [--global_rotation int] [--delay usecs] [--redmin int] [--greenmin int] [--bluemin int] [--redrange int] [--greenrange int] [--bluerange int] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>kaleidescope</i> program draws line segments in a symmetric pattern that evolves over time.</p> <h2>OPTIONS</h2>
<p><i>kaleidescope</i> accepts the following options:</p>
<dl> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--color_mode mono | nice | greedy</b></dt> 
<dd>Specify how kaleidescope uses colors. Mono uses just the default foreground and background colors. Nice uses one color for each segment (specified by nsegments). Greedy uses (ntrails * nsegments) + 1 colors.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--nsegments integer</b></dt> 
<dd>The number of segments to draw. Default is 7.</dd> 
<dt><b>--ntrails integer</b></dt> 
<dd>The number of trails to draw. Default is 100.</dd> 
<dt><b>--local_rotation integer</b></dt> 
<dd>The rate at which segments rotate around their center. Default is -59.</dd> 
<dt><b>--global_rotation integer</b></dt> 
<dd>The rate at which segments rotate around the center of the window. Default is 1.</dd> 
<dt><b>--redmin, --greenmin, --bluemin, --redrange, --greenrange, --bluerange</b></dt> 
<dd>All take an integer argument. When colors are randomly chosen, they are chosen from the interval min to min plus range. The minimums default to 30000. The ranges default to 20000.</dd> 
<dt><b>--delay microseconds</b></dt> 
<dd>How much of a delay should be introduced between steps of the animation. Default is 20000, or about 5 frames a second.</dd> 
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
<p><b>X</b>(1), <b>kaleidescope</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1997 by Ron Tapia. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Ron Tapia &lt;tapia@nmia.com&gt;, 20-Mar-97.</p>
