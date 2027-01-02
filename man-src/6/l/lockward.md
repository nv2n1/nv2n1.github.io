---
title: "lockward(6)"
name: "lockward"
section: "6"
letter: "l"
url: "/docs/linux/man/6-lockward/"
description: "lockward – Rotating spinning color-cycling things"
---

<p>lockward – Rotating spinning color-cycling things</p> <h2>SYNOPSIS</h2>
<pre><code>lockward [--display displayspec] [--root] [--window-id number] [--window] [--visual arg] [--window-id arg] [--delay usec] [--pair] [--fps] [--blink | --no-blink] [--rotateidle-min msec] [--rotateidle-max msec] [--blinkidle-min msec] [--blinkidle-max msec] [--blinkdwell-min msec] [--blinkdwell-max msec]</code></pre><h2>DESCRIPTION</h2>
<p><b>lockward</b> draws a spinning, rotating set of notched wheels overlaid with some flashing effects, using OpenGL. It's a sort of cross between the wards in a combination lock and those old information displays that animated via polarized light.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the ID number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window (default).</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 20000 (50 frames/sec).</dd> 
<dt><b>--blink | --no-blink</b></dt> 
<dd>Enables/disables the blinking effects. Default: Enabled.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd> 
<dt><b>--rotateidle-min <i>milliseconds</i></b></dt> 
 
<dt><b>--rotateidle-max <i>milliseconds</i></b></dt> 
<dd>The minimum and maximum time each spinner will sit idle, in milliseconds. Defaults: Min 1000, max 6000.</dd> 
<dt><b>--blinkidle-min <i>milliseconds</i></b></dt> 
 
<dt><b>--blinkidle-max <i>milliseconds</i></b></dt> 
<dd>The minimum and maximum time between blinking effects, in milliseconds. Defaults: Min 1000, max 9000.</dd> 
<dt><b>--blinkdwell-min <i>milliseconds</i></b></dt> 
 
<dt><b>--blinkdwell-max <i>milliseconds</i></b></dt> 
<dd>The minimum and maximum dwell time for the blinking effects, in milliseconds. This affects how quickly the blinks actually happen. Defaults: Min 100, max 600.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>Default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>Name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Leo L. Schwab &lt;ewhac@best.com&gt;</p>
