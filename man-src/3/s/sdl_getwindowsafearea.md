---
title: "SDL_GetWindowSafeArea(3)"
name: "sdl_getwindowsafearea"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowsafearea/"
description: "SDL_GetWindowSafeArea – Get the safe area for this window."
---

<p>SDL_GetWindowSafeArea – Get the safe area for this window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GetWindowSafeArea(SDL_Window *window, SDL_Rect *rect);</code></pre><h2>DESCRIPTION</h2>
<p>Some devices have portions of the screen which are partially obscured or not interactive, possibly due to on-screen controls, curved edges, camera notches, TV overscan, etc. This function provides the area of the window which is safe to have interactable content. You should continue rendering into the rest of the window, but it should not contain visually important or interactable content.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd> 
<dt><i>rect</i></dt> 
<dd>a pointer filled in with the client area that is safe for interactive content.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
