---
title: "SDL_SetClipboardText(3)"
name: "sdl_setclipboardtext"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setclipboardtext/"
description: "SDL_SetClipboardText – Put UTF-8 text into the clipboard."
---

<p>SDL_SetClipboardText – Put UTF-8 text into the clipboard.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_clipboard.h&gt;
bool SDL_SetClipboardText(const char *text);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>text</i></dt> 
<dd>the text to store in the clipboard.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetClipboardText</b>(3), <b>SDL_HasClipboardText</b>(3)</p>
