---
title: "SDL_UnregisterApp(3)"
name: "sdl_unregisterapp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_unregisterapp/"
description: "SDL_UnregisterApp – Deregister the win32 window class from an SDL_RegisterApp call."
---

<p>SDL_UnregisterApp – Deregister the win32 window class from an <b>SDL_RegisterApp</b> call.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_main.h&gt;
void SDL_UnregisterApp(void);</code></pre><h2>DESCRIPTION</h2>
<p>This can be called to undo the effects of <b>SDL_RegisterApp</b>.</p>
<p>Most applications do not need to, and should not, call this directly; SDL will call it when deinitializing the video subsystem.</p>
<p>It is safe to call this multiple times, as long as every call is eventually paired with a prior call to <b>SDL_RegisterApp</b>. The window class will only be deregistered when the registration counter in <b>SDL_RegisterApp</b> decrements to zero through calls to this function.</p>
 <h2>THREAD SAFETY</h2>
<p>This function is not thread safe.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
