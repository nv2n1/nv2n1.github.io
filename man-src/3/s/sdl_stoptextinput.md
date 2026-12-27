---
title: "SDL_StopTextInput(3)"
name: "sdl_stoptextinput"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_stoptextinput/"
description: "SDL_StopTextInput – Stop receiving any text input events in a window."
---

<p>SDL_StopTextInput – Stop receiving any text input events in a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
bool SDL_StopTextInput(SDL_Window *window);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>SDL_StartTextInput</b>() showed the screen keyboard, this function will hide it.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to disable text input.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_StartTextInput</b>(3)</p>
