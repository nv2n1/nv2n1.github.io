---
title: "SDL_IsMainThread(3)"
name: "sdl_ismainthread"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_ismainthread/"
description: "SDL_IsMainThread – Return whether this is the main thread."
---

<p>SDL_IsMainThread – Return whether this is the main thread.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_init.h&gt;
bool SDL_IsMainThread(void);</code></pre><h2>DESCRIPTION</h2>
<p>On Apple platforms, the main thread is the thread that runs your program's main() entry point. On other platforms, the main thread is the one that calls <b>SDL_Init</b>([SDL_INIT_VIDEO](SDL_INIT_VIDEO)), which should usually be the one that runs your program's main() entry point. If you are using the main callbacks, <b>SDL_AppInit</b>(), <b>SDL_AppIterate</b>(), and <b>SDL_AppQuit</b>() are all called on the main thread.</p>
 <h2>RETURN VALUE</h2>
<p>Returns true if this thread is the main thread, or false otherwise.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RunOnMainThread</b>(3)</p>
