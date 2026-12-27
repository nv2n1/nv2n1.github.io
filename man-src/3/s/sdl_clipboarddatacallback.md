---
title: "SDL_ClipboardDataCallback(3)"
name: "sdl_clipboarddatacallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_clipboarddatacallback/"
description: "SDL_ClipboardDataCallback – Callback function that will be called when data for the specified mime-type is requested by the OS."
---

<p>SDL_ClipboardDataCallback – Callback function that will be called when data for the specified mime-type is requested by the OS.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_clipboard.h&gt;
typedef const void *(SDLCALL *SDL_ClipboardDataCallback)(void *userdata, const char *mime_type, size_t *size);</code></pre><h2>DESCRIPTION</h2>
<p>The callback function is called with NULL as the mime_type when the clipboard is cleared or new data is set. The clipboard is automatically cleared in <b>SDL_Quit</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>a pointer to the provided user data.</dd> 
<dt><i>mime_type</i></dt> 
<dd>the requested mime-type.</dd> 
<dt><i>size</i></dt> 
<dd>a pointer filled in with the length of the returned data.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the data for the provided mime-type. Returning NULL or setting the length to 0 will cause zero length data to be sent to the &quot;receiver&quot;, which should be able to handle this. The returned data will not be freed, so it needs to be retained and dealt with internally.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetClipboardData</b>(3)</p>
