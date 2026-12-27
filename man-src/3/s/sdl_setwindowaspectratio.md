---
title: "SDL_SetWindowAspectRatio(3)"
name: "sdl_setwindowaspectratio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowaspectratio/"
description: "SDL_SetWindowAspectRatio – Request that the aspect ratio of a window's client area be set."
---

<p>SDL_SetWindowAspectRatio – Request that the aspect ratio of a window's client area be set.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowAspectRatio(SDL_Window *window, float min_aspect, float max_aspect);</code></pre><h2>DESCRIPTION</h2>
<p>The aspect ratio is the ratio of width divided by height, e.g. 2560x1600 would be 1.6. Larger aspect ratios are wider and smaller aspect ratios are narrower.</p>
<p>If, at the time of this request, the window in a fixed-size state, such as maximized or fullscreen, the request will be deferred until the window exits this state and becomes resizable again.</p>
<p>On some windowing systems, this request is asynchronous and the new window aspect ratio may not have have been applied immediately upon the return of this function. If an immediate change is required, call <b>SDL_SyncWindow</b>() to block until the changes have taken effect.</p>
<p>When the window size changes, an <b>SDL_EVENT_WINDOW_RESIZED</b> event will be emitted with the new window dimensions. Note that the new dimensions may not match the exact aspect ratio requested, as some windowing systems can restrict the window size in certain scenarios (e.g. constraining the size of the content area to remain within the usable desktop bounds). Additionally, as this is just a request, it can be denied by the windowing system.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to change.</dd> 
<dt><i>min_aspect</i></dt> 
<dd>the minimum aspect ratio of the window, or 0.0f for no limit.</dd> 
<dt><i>max_aspect</i></dt> 
<dd>the maximum aspect ratio of the window, or 0.0f for no limit.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetWindowAspectRatio</b>(3), <b>SDL_SyncWindow</b>(3)</p>
