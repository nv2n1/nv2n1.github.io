---
title: "SDL_TLSID(3)"
name: "sdl_tlsid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_tlsid/"
description: "SDL_TLSID – Thread local storage ID."
---

<p>SDL_TLSID – Thread local storage ID.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_thread.h&gt;
typedef SDL_AtomicInt SDL_TLSID;</code></pre><h2>DESCRIPTION</h2>
<p>0 is the invalid ID. An app can create these and then set data for these IDs that is unique to each thread.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetTLS</b>(3), <b>SDL_SetTLS</b>(3)</p>
