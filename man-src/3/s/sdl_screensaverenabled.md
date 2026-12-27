---
title: "SDL_ScreenSaverEnabled(3)"
name: "sdl_screensaverenabled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_screensaverenabled/"
description: "SDL_ScreenSaverEnabled – Check whether the screensaver is currently enabled."
---

<p>SDL_ScreenSaverEnabled – Check whether the screensaver is currently enabled.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_video.h&gt;
bool SDL_ScreenSaverEnabled(void);</code></pre><h2>DESCRIPTION</h2>
<p>The screensaver is disabled by default.</p>
<p>The default can also be changed using <b>SDL_HINT_VIDEO_ALLOW_SCREENSAVER</b>.</p>
 <h2>RETURN VALUE</h2>
<p>Returns true if the screensaver is enabled, false if it is disabled.</p>
 <h2>THREAD SAFETY</h2>
<p>This function should only be called on the main thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_DisableScreenSaver</b>(3), <b>SDL_EnableScreenSaver</b>(3)</p>
