---
title: "SDL_HasMouse(3)"
name: "sdl_hasmouse"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hasmouse/"
description: "SDL_HasMouse – Return whether a mouse is currently connected."
---

<p>SDL_HasMouse – Return whether a mouse is currently connected.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
bool SDL_HasMouse(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns true if a mouse is connected, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetMice</b>(3)</p>
