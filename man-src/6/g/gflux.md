---
title: "gflux(6)"
name: "gflux"
section: "6"
letter: "g"
url: "/docs/linux/man/6-gflux/"
description: "gflux – rippling surface graphics hack"
---

<p>gflux – rippling surface graphics hack</p> <h2>SYNOPSIS</h2>
<pre><code>gflux [--display host:display.screen] [--window] [--root] [--window-id number][--install] [--visual visual] [--delay microseconds] [--squares num] [--resolution num] [--mode mode] [--flat num] [--speed num] [--rotationx num] [--rotationy num] [--rotationz num] [--waves num] [--waveChange num] [--waveHeight num] [--waveFreq num] [--zoom num] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>gflux</i> program draws a colourfull animated rippling square rotating in 3D space.</p> <h2>OPTIONS</h2>
<p><i>gflux</i> accepts the following options:</p>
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
<dt><b>--squares <i>num</i><i></i></b></dt> 
<dd>Specifies the size of the grid in squares. default 19</dd> 
<dt><b>--resolution <i>num</i><i></i></b></dt> 
<dd>Specifies the wireframe detail of the squares. default 4</dd> 
<dt><b>--mode <i>mode</i><i></i></b></dt> 
<dd>Specifies the draw method: wireframe; solid (meaning a solid colored surface); light (same as solid, but with lighting effects); checker (a texture-mapped checkerboard pattern); or grab (meaning grab an image to manipulate.) <p>When grabbing images, the image will be grabbed from the portion of the screen underlying the window, or from the system's video input, or from a random file on disk, as indicated by the <i>grabDesktopImages</i>, <i>grabVideoFrames</i>, and <i>chooseRandomImages</i> options in the <i>~/.xscreensaver</i> file; see <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1) for more details.</p> </dd> 
<dt><b>--wireframe</b></dt> 
<dd>Same as &quot;-mode wire&quot;.</dd> 
<dt><b>--flat <i>num</i><i></i></b></dt> 
<dd>0 for smooth shading 1 for flat. default 0</dd> 
<dt><b>--speed <i>num</i><i></i></b></dt> 
<dd>Specifies speed of ripples flowing over the surface. default 0.05</dd> 
<dt><b>--rotationx <i>num</i> --rotationy <i>num</i> --rotationz <i>num</i><i></i></b></dt> 
<dd>Specifies the speed of rotation of the surface in these axis</dd> 
<dt><b>--waves <i>num</i><i></i></b></dt> 
<dd>Specifies the number of ripple centres at any one time. Values should be greater than 1. default 3</dd> 
<dt><b>--waveChange <i>num</i><i></i></b></dt> 
<dd>Specifies the duration of a ripple centre. after this they fade away to be reborn elsewhere with a different frequency. default 50</dd> 
<dt><b>--waveHeight <i>num</i><i></i></b></dt> 
<dd>Specifies the height of ripples on the surface. default 1.0</dd> 
<dt><b>--waveFreq <i>num</i><i></i></b></dt> 
<dd>Specifies the maximum frequency of ripples. default 3.0</dd> 
<dt><b>--zoom <i>num</i><i></i></b></dt> 
<dd>Specifies the size of the viewport. Smaller values fill the screen with rippling surface. default 1.0</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>How long to pause between frames. Default is 20000, or 0.02 second.</dd> 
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
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1) <b><a href="/docs/linux/man/1-xscreensaver-settings/">xscreensaver-settings</a></b>(1), <b>xscreensaver-getimage</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000 by Josiah Pease. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Josiah Pease &lt;gflux@jpease.force9.co.uk&gt;, 10-Jun-2000.</p>
