---
title: "speedmine(6)"
name: "speedmine"
section: "6"
letter: "s"
url: "/docs/linux/man/6-speedmine/"
description: "speedmine – simulates speeding down a rocky mineshaft, or a funky dancing worm"
---

<p>speedmine – simulates speeding down a rocky mineshaft, or a funky dancing worm</p> <h2>SYNOPSIS</h2>
<pre><code>speedmine [--display host:display.screen] [--root] [--window] [--window-id number] [--install] [--noinstall] [--visual visual] [--wire] [--nowire] [--worm] [--foreground color] [--background color] [--darkground color] [--lightground color] [--tunnelend color] [--delay microseconds] [--maxspeed number] [--thrust number] [--gravity number] [--vertigo number] [--terrain] [--noterrain] [--smoothness number] [--curviness number] [--twistiness number] [--widening] [--nowidening] [--bumps] [--nobumps] [--bonuses] [--crosshair] [--nocrosshair] [--psychedelic] [--nopsychedelic] [--fps]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>Speedmine!</dt> 
<dd> <p>Down the speedmine, you'll find speed</p> <p>to satisfy your moving needs;</p> <p>So if you're looking for a blast</p> <p>then hit the speedmine, really fast.</p> </dd>
</dl>
<p>Speedworm loves you.</p>
<p>Speedworm likes to bump and grind</p>
<p>and chase her tail, and dance around</p>
<p>she really is a funky friend;</p>
<p>she's made of speed from end to end.</p>
<p>You can configure stuff either with command-line options or X resources.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--display <i>host:display.screen</i></b></dt> 
<dd>Specifies which X display we should use (see the section DISPLAY NAMES in <b>X</b>(1) for more information about this option).</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--noinstall</b></dt> 
<dd>Don't install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual. Possible choices include  </dd>
</dl>
<p>default, best, mono, monochrome, gray, grey, color, staticgray, staticcolor, truecolor, grayscale, greyscale, pseudocolor, directcolor, <i>number</i></p><p>If a decimal or hexadecimal number is used, <b>XGetVisualInfo</b>(3X) is consulted to obtain the required visual.</p> <dl> 
<dt><b>--worm</b></dt> 
<dd>Be a happy spastic worm instead of a tunnel.</dd> 
<dt><b>--wire</b></dt> 
<dd>Specifies that the tunnel/worm should always be rendered in wireframe style.</dd> 
<dt><b>--nowire</b></dt> 
<dd>Specifies that the tunnel/worm should be rendered normally. Note that tunnel rendering may still temporarily switch to wireframe style when a wireframe bonus is hit, if <b>bonuses</b> are enabled.</dd> 
<dt><b>--foreground <i>color</i></b></dt> 
<dd>Specifies the default foreground color.</dd> 
<dt><b>--background <i>color</i></b></dt> 
<dd>Specifies the default background color.</dd> 
<dt><b>--darkground <i>color</i></b></dt> 
<dd>Specifies the color of the darkest portions of the ground (or the worm's belly.) The ground/belly is colored by a gradient between <b>darkground</b> and <b>lightground.</b></dd> 
<dt><b>--lightground <i>color</i></b></dt> 
<dd>Specifies the color of the lightest portions of the ground/belly. The ground/belly is colored by a gradient between <b>darkground</b> and <b>lightground.</b></dd> 
<dt><b>--tunnelend <i>color</i></b></dt> 
<dd>Specifies the color of the light at the end of the tunnel.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>Specifies the delay between drawing successive frames. If you do not specify <b>-sync</b>, some X servers may batch up several drawing operations together, producing a less smooth effect. This is more likely to happen in monochrome mode (on monochrome servers or when <b>--mono</b> is specified).</dd> 
<dt><b>-maxspeed <i>number</i></b></dt> 
<dd>Specifies an upper bound on the speed of normal movement. This does not affect the speed that may be attained when hitting a speed bonus.</dd> 
<dt><b>-thrust <i>number</i></b></dt> 
<dd>Specifies the thrust constantly applied. Positive numbers indicate a forwards thrust, negative numbers indicate a backwards thrust.</dd> 
<dt><b>-gravity <i>number</i></b></dt> 
<dd>Specifies the effect of gravity. Larger numbers will increase acceleration downhill and decrease acceleration uphill.</dd> 
<dt><b>-vertigo <i>number</i></b></dt> 
<dd>Specifies to what level the demo should accentuate the curvature and windiness of the tunnel or worm.</dd> 
<dt><b>-terrain</b></dt> 
<dd>Continuously generate a fractal terrain to simulate the rockiness of the tunnel walls, or the texture of the worm's skin.</dd> 
<dt><b>-noterrain</b></dt> 
<dd>Do not generate terrain. When this option is set, all surfaces are flat.</dd> 
<dt><b>-smoothness <i>number</i></b></dt> 
<dd>When <b>-terrain</b> is set, specifies how smooth the walls or skin are.</dd> 
<dt><b>-curviness <i>number</i></b></dt> 
<dd>Controls how much the generated tunnel (or worm) should curve left and right, and dip up and down.</dd> 
<dt><b>-twistiness <i>number</i></b></dt> 
<dd>Controls how much the generated tunnel (or worm) twists around itself.</dd> 
<dt><b>-widening</b></dt> 
<dd>Specifies that the generated tunnel (or worm) may vary in width.</dd> 
<dt><b>-nowidening</b></dt> 
<dd>Specifies that the average width should be kept constant.</dd> 
<dt><b>-bumps</b></dt> 
<dd>Indicates that the simulation should take the bumpiness of the ground into account and allow the animation to shake and rattle when travelling over rough ground. Or that the worm should be allowed to bump around and shake her booty.</dd> 
<dt><b>-nobumps</b></dt> 
<dd>Indicates that the bumpiness of the ground should be ignored, such that the simulation will glide through the tunnel. Or that the worm should calm down and behave herself.</dd> 
<dt><b>-bonuses</b></dt> 
<dd>Indicates that the demo should include bonus events. These include speed bonuses, spins, and changes of viewpoint and rendering style.</dd> 
<dt><b>-nobonuses</b></dt> 
<dd>Indicates that bonuses should not be included in the demo.</dd> 
<dt><b>-crosshair</b></dt> 
<dd>Specifies that a gaming style crosshair be drawn on the simulation. This serves little purpose but may make hardcore gamers feel more comfortable.</dd> 
<dt><b>-nocrosshair</b></dt> 
<dd>Specifies that no crosshair be drawn.</dd> 
<dt><b>-psychedelic</b></dt> 
<dd>Specifies that a psychedelic colormap should be generated. When this is set, the walls and ground of the tunnel are drawn in an often changing rainbow of colours.</dd> 
<dt><b>-nopsychedelic</b></dt> 
<dd>Specifies that a normal colormap should be used, with muted walls and a grey road.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate and CPU load.</dd>
</dl> <h2>WARNING</h2>
<p>Speedworm is a trained professional. Do not try this at home.</p>
<p>Prolonged viewing of this demo with <b>maxspeed</b> and <b>vertigo</b> above the defaults may have short-term psychological side effects including hyperactivity and attention deficiency.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001, Conrad Parker. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Conrad Parker &lt;conrad@deephackmode.org&gt;, April 2001.</p>
