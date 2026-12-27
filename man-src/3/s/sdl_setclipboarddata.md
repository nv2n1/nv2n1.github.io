---
title: "SDL_SetClipboardData(3)"
name: "sdl_setclipboarddata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setclipboarddata/"
description: "SDL_SetClipboardData – Offer clipboard data to the OS."
---

<p>SDL_SetClipboardData – Offer clipboard data to the OS.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_clipboard.h&gt;
bool SDL_SetClipboardData(SDL_ClipboardDataCallback callback, SDL_ClipboardCleanupCallback cleanup, void *userdata, const char *const *mime_types, size_t num_mime_types);</code></pre><h2>DESCRIPTION</h2>
<p>Tell the operating system that the application is offering clipboard data for each of the provided mime-types. Once another application requests the data the callback function will be called, allowing it to generate and respond with the data for the requested mime-type.</p>
<p>The size of text data does not include any terminator, and the text does not need to be null-terminated (e.g., you can directly copy a portion of a document).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>callback</i></dt> 
<dd>a function pointer to the function that provides the clipboard data.</dd> 
<dt><i>cleanup</i></dt> 
<dd>a function pointer to the function that cleans up the clipboard data.</dd> 
<dt><i>userdata</i></dt> 
<dd>an opaque pointer that will be forwarded to the callbacks.</dd> 
<dt><i>mime_types</i></dt> 
<dd>a list of mime-types that are being offered. SDL copies the given list.</dd> 
<dt><i>num_mime_types</i></dt> 
<dd>the number of mime-types in the mime_types list.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ClearClipboardData</b>(3), <b>SDL_GetClipboardData</b>(3), <b>SDL_HasClipboardData</b>(3)</p>
