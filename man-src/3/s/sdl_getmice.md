---
title: "SDL_GetMice(3)"
name: "sdl_getmice"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getmice/"
description: "SDL_GetMice – Get a list of currently connected mice."
---

<p>SDL_GetMice – Get a list of currently connected mice.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
SDL_MouseID * SDL_GetMice(int *count);</code></pre><h2>DESCRIPTION</h2>
<p>Note that this will include any device or virtual driver that includes mouse functionality, including some game controllers, KVM switches, etc. You should wait for input from a device before you consider it actively in use.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>count</i></dt> 
<dd>a pointer filled in with the number of mice returned, may be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a 0 terminated array of mouse instance IDs or NULL on failure; call <b>SDL_GetError</b>() for more information. This should be freed with <b>SDL_free</b>() when it is no longer needed.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetMouseNameForID</b>(3), <b>SDL_HasMouse</b>(3)</p>
