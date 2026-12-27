---
title: "SDL_GetKeyboardState(3)"
name: "sdl_getkeyboardstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getkeyboardstate/"
description: "SDL_GetKeyboardState – Get a snapshot of the current state of the keyboard."
---

<p>SDL_GetKeyboardState – Get a snapshot of the current state of the keyboard.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
const bool * SDL_GetKeyboardState(int *numkeys);</code></pre><h2>DESCRIPTION</h2>
<p>The pointer returned is a pointer to an internal SDL array. It will be valid for the whole lifetime of the application and should not be freed by the caller.</p>
<p>A array element with a value of true means that the key is pressed and a value of false means that it is not. Indexes into this array are obtained by using <b>SDL_Scancode</b> values.</p>
<p>Use <b>SDL_PumpEvents</b>() to update the state array.</p>
<p>This function gives you the current state after all events have been processed, so if a key or button has been pressed and released before you process events, then the pressed state will never show up in the <b>SDL_GetKeyboardState</b>() calls.</p>
<p>Note: This function doesn't take into account whether shift has been pressed or not.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>numkeys</i></dt> 
<dd>if non-NULL, receives the length of the returned array.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to an array of key states.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-sdl_pumpevents/">SDL_PumpEvents</a></b>(3), <b>SDL_ResetKeyboard</b>(3)</p>
