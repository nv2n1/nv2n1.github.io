---
title: "SDL_DisableScreenSaver(3)"
name: "sdl_disablescreensaver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_disablescreensaver/"
description: "SDL_DisableScreenSaver – Prevent the screen from being blanked by a screen saver."
---

<p>SDL_DisableScreenSaver – Prevent the screen from being blanked by a screen saver.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_DisableScreenSaver(void);</code></pre><h2>DESCRIPTION</h2>
<p>If you disable the screensaver, it is automatically re-enabled when SDL quits.</p>
<p>The screensaver is disabled by default, but this may by changed by <b>SDL_HINT_VIDEO_ALLOW_SCREENSAVER</b>.</p>
 <h2>RETURN VALUE</h2>
<p>Returns true on success or false on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_EnableScreenSaver</b>(3), <b>SDL_ScreenSaverEnabled</b>(3)</p>
