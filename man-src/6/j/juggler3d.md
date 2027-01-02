---
title: "juggler3d(6)"
name: "juggler3d"
section: "6"
letter: "j"
url: "/docs/linux/man/6-juggler3d/"
description: "juggler3d – juggling man screen saver."
---

<p>juggler3d – juggling man screen saver.</p> <h2>SYNOPSIS</h2>
<pre><code>juggler3d [--display host:display.screen ] [--root ] [--window-id number] [--window ] [--mono ] [--install | --noinstall ] [--visual visual ] [--window-id id ] [--pattern pattern ] [--tail number ] [--real | --no-real ] [--describe | --no-describe ] [--balls | --no-balls ] [--clubs | --no-clubs ] [--torches | --no-torches ] [--knives | --no-knives ] [--rings | --no-rings ] [--bballs | --no-bballs ] [--count count ] [--cycles cycles ] [--delay delay ] [--ncolors ncolors ] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Draws a stick-man juggling various collections of objects.</p> <h2>OPTIONS</h2>
<p><i>juggler3d</i> accepts the following options:</p>
<dl> 
<dt><b>--display host:display.screen</b></dt> 
<dd>X11 display to use. Overrides <b>DISPLAY</b> environment variable.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created X window. This is the default.</dd> 
<dt><b>--mono</b></dt> 
<dd>Draw in monochrome.</dd> 
<dt><b>--install | --noinstall</b></dt> 
<dd>Turn on/off installing colormap.</dd> 
<dt><b>--visual visual</b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window-id id</b></dt> 
<dd>Draw on an already existing X window.</dd> 
<dt><b>--pattern &quot; pattern &quot;</b></dt> 
<dd>Specify juggling pattern in annotated <b>site-swap</b> notation. In <b>site-swap</b> notation, the &quot;height&quot; of each throw is given. E.g., &quot;3&quot; is the height needed to juggle a 3-Cascade. Note that these sequences need to be chosen carefully, to avoid collisions. <p>Annotations indicate relative hand movements or tricks:</p> <table> <tr> <td style="text-align: center;"><b>-</b></td> <td>Inside throw (default)</td> </tr> <tr> <td style="text-align: center;"><b>+</b></td> <td>Outside throw</td> </tr> <tr> <td style="text-align: center;"><b>=</b></td> <td>Cross Throw</td> </tr> <tr> <td style="text-align: center;"><b>&amp;</b></td> <td>Cross Catch</td> </tr> <tr> <td style="text-align: center;"><b>x</b></td> <td>Cross Throw and Catch</td> </tr> <tr> <td style="text-align: center;"><b>_</b></td> <td>Bounce</td> </tr> </table> </dd> 
<dt><b>--pattern &quot;[ pattern ]&quot;</b></dt> 
<dd>Specify juggling pattern in annotated <b>Adam</b> notation. Adam notation is a little harder to visualize. Each integer <b>n</b> represents a cyclic permutation of (0...n). The equivalent <b>site-swap</b> value is determined by calculating how many of the permutations it takes to get back to the identity. The largest number used is the same as the number of objects in the pattern. The advantage of Adam notation is that these sequences do not need to be chosen carefully, since all possible sequences are juggle-able. Annotations are the same as in <b>site-swap</b> notation. <p>For example, both of these describe a 3-Shower:</p> </dd>
<dd><b>--pattern &quot;+5 1&quot;</b></dd> 
 
<dd><b>--pattern &quot;[+3 1]&quot;</b> <p>For further examples, see the <b>portfolio</b> list in the source code.</p> </dd></dl>
<dl> 
<dt><b>--tail number</b></dt> 
<dd>Minimum Trail Length. 0 - 100. Default: 1. Objects may override this, for example flaming torches always leave a trail.</dd> 
<dt><b>--real</b>|<b>--no-real</b></dt> 
<dd>Turn on/off real-time juggling. <b>Deprecated.</b> There should be no need to turn off real-time juggling, even on slow systems. Adjust speed using <b>--count</b> above.</dd> 
<dt><b>--describe</b>|<b>--no-describe</b></dt> 
<dd>Turn on/off pattern descriptions.</dd> 
<dt><b>--balls</b>|<b>--no-balls</b></dt> 
<dd>Turn on/off Balls.</dd> 
<dt><b>--clubs</b>|<b>--no-clubs</b></dt> 
<dd>Turn on/off Clubs.</dd> 
<dt><b>--torches</b>|<b>--no-torches</b></dt> 
<dd>Turn on/off Flaming Torches.</dd> 
<dt><b>--knives</b>|<b>--no-knives</b></dt> 
<dd>Turn on/off Knives.</dd> 
<dt><b>--rings</b>|<b>--no-rings</b></dt> 
<dd>Turn on/off Rings.</dd> 
<dt><b>--bballs</b>|<b>--no-bballs</b></dt> 
<dd>Turn on/off Bowling Balls.</dd> 
<dt><b>--count number</b></dt> 
<dd>Speed. 50 - 1000. Default: 200. This determines the expected time interval between a throw and the next catch, in milliseconds.</dd> 
<dt><b>--cycles number</b></dt> 
<dd>Performance Length. 50 - 1000. Default: 1000. Setting this smaller will force the juggler to switch patterns (and objects) more often.</dd> 
<dt><b>--delay delay</b></dt> 
<dd>Additional delay between frames, in microseconds. Default: 10000. <b>Deprecated.</b> Adjust speed using <b>--count</b>.</dd> 
<dt><b>--ncolors ncolors</b></dt> 
<dd>Maximum number of colors to use. Default: 32.</dd> 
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
<p>Copyright © 1996,2000,2002,2004 by Tim Auckland. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Tim Auckland.</p>
<p>Converted to OpenGL by Jamie Zawinski, 2009.</p>
