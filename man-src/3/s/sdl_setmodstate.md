---
title: "sdl_setmodstate(3)"
name: "sdl_setmodstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_setmodstate/"
description: "SDL_SetModState – Set the current key modifier state for the keyboard."
---

<p>SDL_SetModState – Set the current key modifier state for the keyboard.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
void SDL_SetModState(SDL_Keymod modstate);</code></pre><h2>DESCRIPTION</h2>
<p>The inverse of <b>SDL_GetModState</b>(), <b>SDL_SetModState</b>() allows you to impose modifier key states on your application. Simply pass your desired modifier states into <b>modstate</b>. This value may be a bitwise, OR'd combination of <b>SDL_Keymod</b> values.</p>
<p>This does not change the keyboard state, only the key modifier flags that SDL reports.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>modstate</i></dt> 
<dd>the desired <b>SDL_Keymod</b> for the keyboard.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_getmodstate/">SDL_GetModState</a></b>(3)</p>
