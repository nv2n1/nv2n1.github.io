---
title: "SDL_HINT_MOUSE_RELATIVE_WARP_MOTION(3)"
name: "sdl_hint_mouse_relative_warp_motion"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_mouse_relative_warp_motion/"
description: "SDL_HINT_MOUSE_RELATIVE_WARP_MOTION – A variable controlling whether a motion event should be generated for mouse warping in relative mode."
---

<p>SDL_HINT_MOUSE_RELATIVE_WARP_MOTION – A variable controlling whether a motion event should be generated for mouse warping in relative mode.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_MOUSE_RELATIVE_WARP_MOTION "SDL_MOUSE_RELATIVE_WARP_MOTION"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Warping the mouse will not generate a motion event in relative mode</p>
<p>• &quot;1&quot;: Warping the mouse will generate a motion event in relative mode</p>
<p>By default warping the mouse will not generate motion events in relative mode. This avoids the application having to filter out large relative motion due to warping.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
