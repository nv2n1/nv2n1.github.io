---
title: "SDL_ResetKeyboard(3)"
name: "sdl_resetkeyboard"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_resetkeyboard/"
description: "SDL_ResetKeyboard – Clear the state of the keyboard."
---

<p>SDL_ResetKeyboard – Clear the state of the keyboard.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
void SDL_ResetKeyboard(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function will generate key up events for all pressed keys.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetKeyboardState</b>(3)</p>
