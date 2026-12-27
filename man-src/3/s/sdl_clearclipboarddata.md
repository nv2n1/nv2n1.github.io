---
title: "SDL_ClearClipboardData(3)"
name: "sdl_clearclipboarddata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_clearclipboarddata/"
description: "SDL_ClearClipboardData – Clear the clipboard data."
---

<p>SDL_ClearClipboardData – Clear the clipboard data.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_clipboard.h&gt;
bool SDL_ClearClipboardData(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetClipboardData</b>(3)</p>
