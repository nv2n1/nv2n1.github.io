---
title: "SDL_HasKeyboard(3)"
name: "sdl_haskeyboard"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_haskeyboard/"
description: "SDL_HasKeyboard – Return whether a keyboard is currently connected."
---

<p>SDL_HasKeyboard – Return whether a keyboard is currently connected.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
bool SDL_HasKeyboard(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns true if a keyboard is connected, false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetKeyboards</b>(3)</p>
