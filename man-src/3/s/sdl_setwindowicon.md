---
title: "SDL_SetWindowIcon(3)"
name: "sdl_setwindowicon"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowicon/"
description: "SDL_SetWindowIcon – Set the icon for a window."
---

<p>SDL_SetWindowIcon – Set the icon for a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowIcon(SDL_Window *window, SDL_Surface *icon);</code></pre><h2>DESCRIPTION</h2>
<p>If this function is passed a surface with alternate representations added using <b>SDL_AddSurfaceAlternateImage</b>(), the surface will be interpreted as the content to be used for 100% display scale, and the alternate representations will be used for high DPI situations. For example, if the original surface is 32x32, then on a 2x macOS display or 200% display scale on Windows, a 64x64 version of the image will be used, if available. If a matching version of the image isn't available, the closest larger size image will be downscaled to the appropriate size and be used instead, if available. Otherwise, the closest smaller image will be upscaled and be used instead.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to change.</dd> 
<dt><i>icon</i></dt> 
<dd>an <b>SDL_Surface</b> structure containing the icon for the window.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddSurfaceAlternateImage</b>(3)</p>
