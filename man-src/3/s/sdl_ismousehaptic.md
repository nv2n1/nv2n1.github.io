---
title: "SDL_IsMouseHaptic(3)"
name: "sdl_ismousehaptic"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_ismousehaptic/"
description: "SDL_IsMouseHaptic – Query whether or not the current mouse has haptic capabilities."
---

<p>SDL_IsMouseHaptic – Query whether or not the current mouse has haptic capabilities.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_haptic.h&gt;
bool SDL_IsMouseHaptic(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns true if the mouse is haptic or false if it isn't.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_OpenHapticFromMouse</b>(3)</p>
