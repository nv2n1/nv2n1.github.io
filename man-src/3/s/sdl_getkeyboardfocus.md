---
title: "SDL_GetKeyboardFocus(3)"
name: "sdl_getkeyboardfocus"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getkeyboardfocus/"
description: "SDL_GetKeyboardFocus – Query the window which currently has keyboard focus."
---

<p>SDL_GetKeyboardFocus – Query the window which currently has keyboard focus.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
SDL_Window * SDL_GetKeyboardFocus(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns the window with keyboard focus.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
