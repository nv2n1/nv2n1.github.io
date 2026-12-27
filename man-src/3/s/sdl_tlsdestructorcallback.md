---
title: "SDL_TLSDestructorCallback(3)"
name: "sdl_tlsdestructorcallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_tlsdestructorcallback/"
description: "SDL_TLSDestructorCallback – The callback used to cleanup data passed to SDL_SetTLS."
---

<p>SDL_TLSDestructorCallback – The callback used to cleanup data passed to <b>SDL_SetTLS</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_thread.h&gt;
typedef void (SDLCALL *SDL_TLSDestructorCallback)(void *value);</code></pre><h2>DESCRIPTION</h2>
<p>This is called when a thread exits, to allow an app to free any resources.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>value</i></dt> 
<dd>a pointer previously handed to <b>SDL_SetTLS</b>.  </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_SetTLS</b>(3)</p>
