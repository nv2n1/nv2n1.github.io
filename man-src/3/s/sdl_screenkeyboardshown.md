---
title: "SDL_ScreenKeyboardShown(3)"
name: "sdl_screenkeyboardshown"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_screenkeyboardshown/"
description: "SDL_ScreenKeyboardShown – Check whether the screen keyboard is shown for given window."
---

<p>SDL_ScreenKeyboardShown – Check whether the screen keyboard is shown for given window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_keyboard.h&gt;
bool SDL_ScreenKeyboardShown(SDL_Window *window);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>window</i></dt> 
<dd>the window for which screen keyboard should be queried.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if screen keyboard is shown or false if not.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HasScreenKeyboardSupport</b>(3)</p>
