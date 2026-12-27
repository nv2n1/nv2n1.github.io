---
title: "SDL_MainThreadCallback(3)"
name: "sdl_mainthreadcallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_mainthreadcallback/"
description: "SDL_MainThreadCallback – Callback run on the main thread."
---

<p>SDL_MainThreadCallback – Callback run on the main thread.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_init.h&gt;
typedef void (SDLCALL *SDL_MainThreadCallback)(void *userdata);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>userdata</i></dt> 
<dd>an app-controlled pointer that is passed to the callback.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_RunOnMainThread</b>(3)</p>
