---
title: "SDL_GetClipboardMimeTypes(3)"
name: "sdl_getclipboardmimetypes"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getclipboardmimetypes/"
description: "SDL_GetClipboardMimeTypes – Retrieve the list of mime types available in the clipboard."
---

<p>SDL_GetClipboardMimeTypes – Retrieve the list of mime types available in the clipboard.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_clipboard.h&gt;
char ** SDL_GetClipboardMimeTypes(size_t *num_mime_types);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>num_mime_types</i></dt> 
<dd>a pointer filled with the number of mime types, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a null-terminated array of strings with mime types, or NULL on failure; call <b>SDL_GetError</b>() for more information. This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetClipboardData</b>(3)</p>
