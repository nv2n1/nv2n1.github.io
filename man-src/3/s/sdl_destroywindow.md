---
title: "SDL_DestroyWindow(3)"
name: "sdl_destroywindow"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_destroywindow/"
description: "SDL_DestroyWindow – Destroy a window."
---

<p>SDL_DestroyWindow – Destroy a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
void SDL_DestroyWindow(SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>Any child windows owned by the window will be recursively destroyed as well.</p>
<p>Note that on some platforms, the visible window may not actually be removed from the screen until the SDL event loop is pumped again, even though the <b>SDL_Window</b> is no longer valid after this call.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_CreatePopupWindow</b>(3), <b>SDL_CreateWindow</b>(3), <b>SDL_CreateWindowWithProperties</b>(3)</p>
