---
title: "SDL_SetWindowModal(3)"
name: "sdl_setwindowmodal"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowmodal/"
description: "SDL_SetWindowModal – Toggle the state of the window as modal."
---

<p>SDL_SetWindowModal – Toggle the state of the window as modal.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowModal(SDL_Window *window, bool modal);</code></pre><h2>DESCRIPTION</h2>
<p>To enable modal status on a window, the window must currently be the child window of a parent, or toggling modal status on will fail.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window on which to set the modal state.</dd> 
<dt><i>modal</i></dt> 
<dd>true to toggle modal status on, false to toggle it off.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowParent</b>(3), <b>SDL_WINDOW_MODAL</b>(3)</p>
