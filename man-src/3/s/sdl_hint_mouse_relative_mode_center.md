---
title: "SDL_HINT_MOUSE_RELATIVE_MODE_CENTER(3)"
name: "sdl_hint_mouse_relative_mode_center"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_mouse_relative_mode_center/"
description: "SDL_HINT_MOUSE_RELATIVE_MODE_CENTER – A variable controlling whether relative mouse mode constrains the mouse to the center of the window."
---

<p>SDL_HINT_MOUSE_RELATIVE_MODE_CENTER – A variable controlling whether relative mouse mode constrains the mouse to the center of the window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_MOUSE_RELATIVE_MODE_CENTER "SDL_MOUSE_RELATIVE_MODE_CENTER"</code></pre><h2>DESCRIPTION</h2>
<p>Constraining to the center of the window works better for FPS games and when the application is running over RDP. Constraining to the whole window works better for 2D games and increases the chance that the mouse will be in the correct position when using high DPI mice.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Relative mouse mode constrains the mouse to the window.</p>
<p>• &quot;1&quot;: Relative mouse mode constrains the mouse to the center of the window. (default)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
