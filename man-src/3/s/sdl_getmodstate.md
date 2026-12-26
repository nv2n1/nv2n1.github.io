---
title: "sdl_getmodstate(3)"
name: "sdl_getmodstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getmodstate/"
description: "SDL_GetModState – Get the current key modifier state for the keyboard."
---

<p>SDL_GetModState – Get the current key modifier state for the keyboard.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
SDL_Keymod SDL_GetModState(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns an OR'd combination of the modifier keys for the keyboard.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetKeyboardState</b>(3), <b><a href="/docs/linux/man/3-sdl_setmodstate/">SDL_SetModState</a></b>(3)</p>
