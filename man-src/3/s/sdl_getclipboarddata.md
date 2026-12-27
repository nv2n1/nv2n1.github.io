---
title: "SDL_GetClipboardData(3)"
name: "sdl_getclipboarddata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getclipboarddata/"
description: "SDL_GetClipboardData – Get the data from the clipboard for a given mime type."
---

<p>SDL_GetClipboardData – Get the data from the clipboard for a given mime type.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_clipboard.h&gt;
void * SDL_GetClipboardData(const char *mime_type, size_t *size);</code></pre><h2>DESCRIPTION</h2>
<p>The size of text data does not include the terminator, but the text is guaranteed to be null-terminated.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mime_type</i></dt> 
<dd>the mime type to read from the clipboard.</dd> 
<dt><i>size</i></dt> 
<dd>a pointer filled in with the length of the returned data.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the retrieved data buffer or NULL on failure; call <b>SDL_GetError</b>() for more information. This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HasClipboardData</b>(3), <b>SDL_SetClipboardData</b>(3)</p>
