---
title: "SDL_MouseButtonFlags(3)"
name: "sdl_mousebuttonflags"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_mousebuttonflags/"
description: "SDL_MouseButtonFlags – A bitmask of pressed mouse buttons, as reported by SDL_GetMouseState, etc."
---

<p>SDL_MouseButtonFlags – A bitmask of pressed mouse buttons, as reported by <b>SDL_GetMouseState</b>, etc.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
typedef Uint32 SDL_MouseButtonFlags;
#define SDL_BUTTON_LEFT     1
#define SDL_BUTTON_MIDDLE   2
#define SDL_BUTTON_RIGHT    3
#define SDL_BUTTON_X1       4
#define SDL_BUTTON_X2       5
#define SDL_BUTTON_MASK(X)  (1u &lt;&lt; ((X)-1))
#define SDL_BUTTON_LMASK    SDL_BUTTON_MASK(SDL_BUTTON_LEFT)
#define SDL_BUTTON_MMASK    SDL_BUTTON_MASK(SDL_BUTTON_MIDDLE)
#define SDL_BUTTON_RMASK    SDL_BUTTON_MASK(SDL_BUTTON_RIGHT)
#define SDL_BUTTON_X1MASK   SDL_BUTTON_MASK(SDL_BUTTON_X1)
#define SDL_BUTTON_X2MASK   SDL_BUTTON_MASK(SDL_BUTTON_X2)</code></pre><h2>DESCRIPTION</h2>
<p>• Button 1: Left mouse button</p>
<p>• Button 2: Middle mouse button</p>
<p>• Button 3: Right mouse button</p>
<p>• Button 4: Side mouse button 1</p>
<p>• Button 5: Side mouse button 2</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_getmousestate/">SDL_GetMouseState</a></b>(3), <b>SDL_GetGlobalMouseState</b>(3), <b><a href="/docs/linux/man/3-sdl_getrelativemousestate/">SDL_GetRelativeMouseState</a></b>(3)</p>
