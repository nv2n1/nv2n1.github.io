---
title: "lavalite(6)"
name: "lavalite"
section: "6"
letter: "l"
url: "/docs/linux/man/6-lavalite/"
description: "lavalite – 3D OpenGL simulation of a Lavalite."
---

<p>lavalite – 3D OpenGL simulation of a Lavalite.</p> <h2>SYNOPSIS</h2>
<pre><code>lavalite [--display host:display.screen] [--window] [--root] [--window-id number] [--visual visual] [--delay microseconds] [--fps] [--style style ] [--spin xyz ] [--no-spin ] [--speed float ] [--resolution integer ] [--count integer ] [--no-smooth ] [--wireframe ] [--impatient ] [--lava-color color ] [--fluid-color color ] [--base-color color ] [--table-color color ] [--fluid-texture filename ] [--base-texture filename ] [--table-texture filename ]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>lavalite</i> program displays a 3D simulation of the famous lamp of the same name. It requires a fast computer with fast OpenGL support.</p> <h2>OPTIONS</h2>
<p><i>lavalite</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--visual <i>visual</i><i></i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--style <i>style</i><i></i></b></dt> 
<dd>Specify which model of lamp to draw. Available models are: <b>Classic</b>, <b>Giant</b>, <b>Cone</b>, and <b>Rocket</b>. Default: random.</dd> 
<dt><b>--spin <i>xyz</i></b></dt> 
<dd>Around which axes the model should auto-spin. Defaults to &quot;Z&quot;, meaning it rotates horizontally, but otherwise pitch or roll.</dd> 
<dt><b>--no-spin</b></dt> 
<dd>Same as <b>--spin ''</b>.</dd> 
<dt><b>--speed <i>float</i></b></dt> 
<dd>A number controlling the frequency at which new blobs launch: you can think of this as being related to the the heat of the lightbulb in the base. Default: 0.003.</dd> 
<dt><b>--delay <i>usecs</i></b></dt> 
<dd>The delay between steps of the animation; default is 30000 (0.03 second.)</dd> 
<dt><b>--resolution <i>integer</i></b></dt> 
<dd>The size of the grid from which the mesh is created that is used to polygonize the blobs. higher values will give very smooth looking blobs, at the expense of speed. Default: 40. <p>The options &quot;-resolution 10 -no-smooth&quot; look kind of interesting.</p> </dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd> 
<dt><b>--count <i>integer</i></b></dt> 
<dd>The maximum number of blobs that can be in motion at once. Default: 3.</dd> 
<dt><b>--no-smooth</b></dt> 
<dd>Turn off smoothing: the objects in the scene will be facetted.</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Render all objects in wireframe instead of as solids.</dd> 
<dt><b>--impatient</b></dt> 
<dd>Provide this option if you are. This will pre-warm the lamp, so when it starts up, the first frame will show a blob already halfway up the lamp.</dd> 
<dt><b>--lava-color <i>color</i></b></dt> 
<dd>Specifies the color of the blobbies. Default: red.</dd> 
<dt><b>--fluid-color <i>color</i></b></dt> 
<dd>Specifies the color of the fluid that the blobbies float in. Default: light blue.</dd> 
<dt><b>--base-color <i>color</i></b></dt> 
<dd>Specifies the color of the lamp base, and the cap on top of the bottle. Default: very dark gray.</dd> 
<dt><b>--table-color <i>color</i></b></dt> 
<dd>Specifies the color of the table that the lamp is sitting on. Default: black (meaning it is invisible.)</dd> 
<dt><b>--fluid-texture <i>filename</i></b></dt> 
<dd>An image file to wrap around the glass. <p>Note that on most systems, GL textures must have dimensions that are a power of two.</p> <p>Note also that colors and textures are both applied: so, if you apply a texture and it isn't showing up, try specifying the corresponding color as &quot;white&quot;. Otherwise, the combination of the two might be too dark to see.</p> </dd> 
<dt><b>--base-texture <i>filename</i></b></dt> 
<dd>An image file to wrap around the base of the lamp, and the cap on top of the bottle.</dd> 
<dt><b>--table-texture <i>texture</i></b></dt> 
<dd>An image file to spread across the table that the lamp is sitting on.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <br/> https://www.mathmos.com/ <br/> https://web.archive.org/web/20010418035116/https%3A//www.lavarnd.org/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p>
<p>LAVA LITE® and the configuration of the LAVA® brand motion lamp are registered trademarks of Haggerty Enterprises, Inc. The configuration of the globe and base of the motion lamp are registered trademarks of Haggerty Enterprises, Inc. in the U.S.A. and in other countries around the world.</p>
 <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;</p>
