---
title: "SDL_ShowWindowSystemMenu(3)"
name: "sdl_showwindowsystemmenu"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_showwindowsystemmenu/"
description: "SDL_ShowWindowSystemMenu – Display the system-level window menu."
---

<p>SDL_ShowWindowSystemMenu – Display the system-level window menu.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_ShowWindowSystemMenu(SDL_Window *window, int x, int y);</code></pre><h2>DESCRIPTION</h2>
<p>This default window menu is provided by the system and on some platforms provides functionality for setting or changing privileged state on the window, such as moving it between workspaces or displays, or toggling the always-on-top property.</p>
<p>On platforms or desktops where this is unsupported, this function does nothing.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window for which the menu will be displayed.</dd> 
<dt><i>x</i></dt> 
<dd>the x coordinate of the menu, relative to the origin (top-left) of the client area.</dd> 
<dt><i>y</i></dt> 
<dd>the y coordinate of the menu, relative to the origin (top-left) of the client area.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
