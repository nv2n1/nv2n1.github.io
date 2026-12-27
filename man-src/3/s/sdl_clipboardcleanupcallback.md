---
title: "SDL_ClipboardCleanupCallback(3)"
name: "sdl_clipboardcleanupcallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_clipboardcleanupcallback/"
description: "SDL_ClipboardCleanupCallback – Callback function that will be called when the clipboard is cleared, or when new data is set."
---

<p>SDL_ClipboardCleanupCallback – Callback function that will be called when the clipboard is cleared, or when new data is set.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_clipboard.h&gt;
typedef void (SDLCALL *SDL_ClipboardCleanupCallback)(void *userdata);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>a pointer to the provided user data.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetClipboardData</b>(3)</p>
