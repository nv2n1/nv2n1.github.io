---
title: "SDL_GetClosestFullscreenDisplayMode(3)"
name: "sdl_getclosestfullscreendisplaymode"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getclosestfullscreendisplaymode/"
description: "SDL_GetClosestFullscreenDisplayMode – Get the closest match to the requested display mode."
---

<p>SDL_GetClosestFullscreenDisplayMode – Get the closest match to the requested display mode.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_GetClosestFullscreenDisplayMode(SDL_DisplayID displayID, int w, int h, float refresh_rate, bool include_high_density_modes, SDL_DisplayMode *closest);</code></pre><h2>DESCRIPTION</h2>
<p>The available display modes are scanned and <b>closest</b> is filled in with the closest mode matching the requested mode and returned. The mode format and refresh rate default to the desktop mode if they are set to 0. The modes are scanned with size being first priority, format being second priority, and finally checking the refresh rate. If all the available modes are too small, then false is returned.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>displayID</i></dt> 
<dd>the instance ID of the display to query.</dd> 
<dt><i>w</i></dt> 
<dd>the width in pixels of the desired display mode.</dd> 
<dt><i>h</i></dt> 
<dd>the height in pixels of the desired display mode.</dd> 
<dt><i>refresh_rate</i></dt> 
<dd>the refresh rate of the desired display mode, or 0.0f for the desktop refresh rate.</dd> 
<dt><i>include_high_density_modes</i></dt> 
<dd>boolean to include high density modes in the search.</dd> 
<dt><i>closest</i></dt> 
<dd>a pointer filled in with the closest display mode equal to or larger than the desired mode.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetDisplays</b>(3), <b>SDL_GetFullscreenDisplayModes</b>(3)</p>
