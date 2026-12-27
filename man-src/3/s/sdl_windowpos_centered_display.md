---
title: "SDL_WINDOWPOS_CENTERED_DISPLAY(3)"
name: "sdl_windowpos_centered_display"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_windowpos_centered_display/"
description: "SDL_WINDOWPOS_CENTERED_DISPLAY – Used to indicate that the window position should be centered."
---

<p>SDL_WINDOWPOS_CENTERED_DISPLAY – Used to indicate that the window position should be centered.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
#define SDL_WINDOWPOS_CENTERED_DISPLAY(X)  (SDL_WINDOWPOS_CENTERED_MASK|(X))</code></pre><h2>DESCRIPTION</h2>
<p><b>SDL_WINDOWPOS_CENTERED</b> is the same, but always uses the primary display instead of specifying one.</p>
 <h2>MACRO PARAMETERS</h2>
<dl> 
<dt><i>X</i></dt> 
<dd>the <b>SDL_DisplayID</b> of the display to use.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetWindowPosition</b>(3)</p>
