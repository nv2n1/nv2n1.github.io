---
title: "pekwm_bg(1)"
name: "pekwm_bg"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pekwm_bg/"
description: "pekwm_bg – a simple background setting application k"
---

<p>pekwm_bg – a simple background setting application k</p>

 <h2>SYNOPSIS</h2>
<pre><code>pekwm_bg [--display] texture</code></pre><h2>DESCRIPTION</h2>
<p>pekwm_bg is a simple background setting application bundled together with pekwm and is typically run whenever a theme has a background texture specified.</p>

<p>pekwm_bg repeats the texture on each head, making images appear once for every available head.</p>

<p>pekwm_bg accepts textures in the same format as pekwm themes where the most common ones for backgrounds are:</p>
 <ul> <li><b>Image</b> background.png#scaled, background.png scaled to screen size.</li> <li><b>Solid</b> #eeeeee, solid color.</li> <li><b>LinesHorz</b> 33% #afadbf #9f9daf #afadbf, 3 horizontal lines.  </li>
</ul> 
 <h2>OPTIONS</h2>
<p><b>--daemon</b>, run as daemon.</p>

<p><b>--display</b> <i>DISPLAY</i> Connect to DISPLAY instead of DISPLAY set in environment.</p>

<p><b>--help</b> Show help information.</p>

<p><b>--load-dir</b> DIR Load images from specified directory.</p>

<p><b>--stop</b> Stop running pekwm_bg daemon.</p>
