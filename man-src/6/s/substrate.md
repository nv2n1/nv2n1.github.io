---
title: "substrate(6)"
name: "substrate"
section: "6"
letter: "s"
url: "/docs/linux/man/6-substrate/"
description: "substrate – Grow crystal-like lines on a computational substrate"
---

<p>substrate – Grow crystal-like lines on a computational substrate</p> <h2>SYNOPSIS</h2>
<pre><code>substrate [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--foreground color] [--background color] [--wireframe] [--max-cycles cyclecount] [--growth-delay delayms] [--initial-cracks numinitial] [--max-cracks nummax] [--sand-grains numgrains] [--circle-percent circlepercent] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>Lines like crystals grow on a computational substrate. A simple perpendicular growth rule creates intricate city-like structures. Optionally, cracks may also be circular, producing a cityscape more familiar to places for which city planning is a distant, theoretical concern.</p> <h2>OPTIONS</h2>
<p><i>substrate</i> accepts the following options:</p>
<dl> 
<dt><b>--wireframe (Default: <i>False</i>)</b></dt> 
<dd>Don't draw sand-painting colored effects, only make a wireframe.</dd> 
<dt><b>--max-cycles <i>cyclecount</i> (Default: <i>10000</i>)</b></dt> 
<dd>Maximum number of growth cycles before restarting. The higher this is, the more complex the art.</dd> 
<dt><b>--growth-delay <i>delayms</i> (Default: <i>18000</i>)</b></dt> 
<dd>Delay in ms between growth cycles. More delay, slower (but smoother and less CPU intensive) art.</dd> 
<dt><b>--initial-cracks <i>numinitial</i> (Default: <i>3</i>)</b></dt> 
<dd>Initial number of cracks in the substrate</dd> 
<dt><b>--max-cracks <i>nummax</i> (Default: <i>100</i>)</b></dt> 
<dd>Maximum number of cracks in the substrate at a single time</dd> 
<dt><b>--sand-grains <i>numgrains</i> (Default: <i>64</i>)</b></dt> 
<dd>Number of sand grains dropped during coloring. More grains cause a denser colour but use more cpu power.</dd> 
<dt><b>--circle-percent <i>circlepercent</i> (Default: <i>0</i>)</b></dt> 
<dd>The percentage of the cracks will be circular.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd>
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
<p>Copyright © 2003 by J. Tarbell &lt;complex@complexification.net&gt;. <br/> XScreenSaver port: Mike Kershaw &lt;dragorn@kismetwireless.net&gt;</p> <h2>AUTHOR</h2>
<p>J. Tarbell &lt;complex@complexification.net&gt;, Jun 2003. <br/> Mike Kershaw &lt;dragorn@kismetwireless.net&gt;, Oct 2004.</p>
