---
title: "SDL_GetWindowICCProfile(3)"
name: "sdl_getwindowiccprofile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getwindowiccprofile/"
description: "SDL_GetWindowICCProfile – Get the raw ICC profile data for the screen the window is currently on."
---

<p>SDL_GetWindowICCProfile – Get the raw ICC profile data for the screen the window is currently on.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
void * SDL_GetWindowICCProfile(SDL_Window *window, size_t *size);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to query.</dd> 
<dt><i>size</i></dt> 
<dd>the size of the ICC profile.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the raw ICC profile data on success or NULL on failure; call <b>SDL_GetError</b>() for more information. This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
