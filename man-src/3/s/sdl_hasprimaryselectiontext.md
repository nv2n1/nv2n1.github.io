---
title: "SDL_HasPrimarySelectionText(3)"
name: "sdl_hasprimaryselectiontext"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hasprimaryselectiontext/"
description: "SDL_HasPrimarySelectionText – Query whether the primary selection exists and contains a non-empty text string."
---

<p>SDL_HasPrimarySelectionText – Query whether the primary selection exists and contains a non-empty text string.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_clipboard.h&gt;
bool SDL_HasPrimarySelectionText(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns true if the primary selection has text, or false if it does not.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetPrimarySelectionText</b>(3), <b>SDL_SetPrimarySelectionText</b>(3)</p>
