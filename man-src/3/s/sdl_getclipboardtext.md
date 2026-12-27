---
title: "SDL_GetClipboardText(3)"
name: "sdl_getclipboardtext"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getclipboardtext/"
description: "SDL_GetClipboardText – Get UTF-8 text from the clipboard."
---

<p>SDL_GetClipboardText – Get UTF-8 text from the clipboard.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_clipboard.h&gt;
char * SDL_GetClipboardText(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns an empty string if there is not enough memory left for a copy of the clipboard's content.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the clipboard text on success or an empty string on failure; call <b>SDL_GetError</b>() for more information. This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HasClipboardText</b>(3), <b>SDL_SetClipboardText</b>(3)</p>
