---
title: "SDL_hid_exit(3)"
name: "sdl_hid_exit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hid_exit/"
description: "SDL_hid_exit – Finalize the HIDAPI library."
---

<p>SDL_hid_exit – Finalize the HIDAPI library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hidapi.h&gt;
int SDL_hid_exit(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function frees all of the static data associated with HIDAPI. It should be called at the end of execution to avoid memory leaks.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success or a negative error code on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_hid_init</b>(3)</p>
