---
title: "SDL_CursorVisible(3)"
name: "sdl_cursorvisible"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_cursorvisible/"
description: "SDL_CursorVisible – Return whether the cursor is currently being shown."
---

<p>SDL_CursorVisible – Return whether the cursor is currently being shown.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_mouse.h&gt;
bool SDL_CursorVisible(void);</code></pre><h2>RETURN VALUE</h2>
<p>Returns <b>true</b> if the cursor is being shown, or <b>false</b> if the cursor is hidden.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_HideCursor</b>(3), <b><a href="/docs/linux/man/3-sdl_showcursor/">SDL_ShowCursor</a></b>(3)</p>
