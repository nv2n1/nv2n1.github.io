---
title: "SDL_WINDOWPOS_UNDEFINED_DISPLAY(3)"
name: "sdl_windowpos_undefined_display"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_windowpos_undefined_display/"
description: "SDL_WINDOWPOS_UNDEFINED_DISPLAY – Used to indicate that you don't care what the window position is."
---

<p>SDL_WINDOWPOS_UNDEFINED_DISPLAY – Used to indicate that you don't care what the window position is.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
#define SDL_WINDOWPOS_UNDEFINED_DISPLAY(X)  (SDL_WINDOWPOS_UNDEFINED_MASK|(X))</code></pre><h2>DESCRIPTION</h2>
<p>If you _really_ don't care, <b>SDL_WINDOWPOS_UNDEFINED</b> is the same, but always uses the primary display instead of specifying one.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>X</i></dt> 
<dd>the <b>SDL_DisplayID</b> of the display to use.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowPosition</b>(3)</p>
