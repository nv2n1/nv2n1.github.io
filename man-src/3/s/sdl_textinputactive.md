---
title: "SDL_TextInputActive(3)"
name: "sdl_textinputactive"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_textinputactive/"
description: "SDL_TextInputActive – Check whether or not Unicode text input events are enabled for a window."
---

<p>SDL_TextInputActive – Check whether or not Unicode text input events are enabled for a window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
bool SDL_TextInputActive(SDL_Window *window);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window to check.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if text input events are enabled else false.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_StartTextInput</b>(3)</p>
