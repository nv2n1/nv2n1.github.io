---
title: "SDL_HasClipboardData(3)"
name: "sdl_hasclipboarddata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hasclipboarddata/"
description: "SDL_HasClipboardData – Query whether there is data in the clipboard for the provided mime type."
---

<p>SDL_HasClipboardData – Query whether there is data in the clipboard for the provided mime type.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_clipboard.h&gt;
bool SDL_HasClipboardData(const char *mime_type);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mime_type</i></dt> 
<dd>the mime type to check for data.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if data exists in the clipboard for the provided mime type, false if it does not.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetClipboardData</b>(3), <b>SDL_GetClipboardData</b>(3)</p>
