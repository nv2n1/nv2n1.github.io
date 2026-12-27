---
title: "SDL_SetWindowParent(3)"
name: "sdl_setwindowparent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setwindowparent/"
description: "SDL_SetWindowParent – Set the window as a child of a parent window."
---

<p>SDL_SetWindowParent – Set the window as a child of a parent window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_SetWindowParent(SDL_Window *window, SDL_Window *parent);</code></pre><h2>DESCRIPTION</h2>
<p>If the window is already the child of an existing window, it will be reparented to the new owner. Setting the parent window to NULL unparents the window and removes child window status.</p>
<p>If a parent window is hidden or destroyed, the operation will be recursively applied to child windows. Child windows hidden with the parent that did not have their hidden status explicitly set will be restored when the parent is shown.</p>
<p>Attempting to set the parent of a window that is currently in the modal state will fail. Use <b>SDL_SetWindowModal</b>() to cancel the modal status before attempting to change the parent.</p>
<p>Popup windows cannot change parents and attempts to do so will fail.</p>
<p>Setting a parent window that is currently the sibling or descendent of the child window results in undefined behavior.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window that should become the child of a parent.</dd> 
<dt><i>parent</i></dt> 
<dd>the new parent window for the child window.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowModal</b>(3)</p>
