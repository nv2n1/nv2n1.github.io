---
title: "SDL_hid_init(3)"
name: "sdl_hid_init"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hid_init/"
description: "SDL_hid_init – Initialize the HIDAPI library."
---

<p>SDL_hid_init – Initialize the HIDAPI library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hidapi.h&gt;
int SDL_hid_init(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function initializes the HIDAPI library. Calling it is not strictly necessary, as it will be called automatically by <b>SDL_hid_enumerate</b>() and any of the <b>SDL_hid_open_</b>*() functions if it is needed. This function should be called at the beginning of execution however, if there is a chance of HIDAPI handles being opened by different threads simultaneously.</p>
<p>Each call to this function should have a matching call to <b>SDL_hid_exit</b>()</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success or a negative error code on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_hid_exit</b>(3)</p>
