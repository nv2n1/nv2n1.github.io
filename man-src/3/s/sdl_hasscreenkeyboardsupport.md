---
title: "SDL_HasScreenKeyboardSupport(3)"
name: "sdl_hasscreenkeyboardsupport"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hasscreenkeyboardsupport/"
description: "SDL_HasScreenKeyboardSupport – Check whether the platform has screen keyboard support."
---

<p>SDL_HasScreenKeyboardSupport – Check whether the platform has screen keyboard support.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
bool SDL_HasScreenKeyboardSupport(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns true if the platform has some screen keyboard support or false if not.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_StartTextInput</b>(3), <b>SDL_ScreenKeyboardShown</b>(3)</p>
