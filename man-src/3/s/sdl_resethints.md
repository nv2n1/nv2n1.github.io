---
title: "SDL_ResetHints(3)"
name: "sdl_resethints"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_resethints/"
description: "SDL_ResetHints – Reset all hints to the default values."
---

<p>SDL_ResetHints – Reset all hints to the default values.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
void SDL_ResetHints(void);</code></pre><h2>DESCRIPTION</h2>
<p>This will reset all hints to the value of the associated environment variable, or NULL if the environment isn't set. Callbacks will be called normally with this change.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_ResetHint</b>(3)</p>
