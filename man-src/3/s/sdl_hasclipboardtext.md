---
title: "SDL_HasClipboardText(3)"
name: "sdl_hasclipboardtext"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hasclipboardtext/"
description: "SDL_HasClipboardText – Query whether the clipboard exists and contains a non-empty text string."
---

<p>SDL_HasClipboardText – Query whether the clipboard exists and contains a non-empty text string.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_clipboard.h&gt;
bool SDL_HasClipboardText(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns true if the clipboard has text, or false if it does not.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetClipboardText</b>(3), <b>SDL_SetClipboardText</b>(3)</p>
