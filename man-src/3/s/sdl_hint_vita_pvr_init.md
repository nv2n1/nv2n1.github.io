---
title: "SDL_HINT_VITA_PVR_INIT(3)"
name: "sdl_hint_vita_pvr_init"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_vita_pvr_init/"
description: "SDL_HINT_VITA_PVR_INIT – A variable controlling whether to perform PVR initialization on the PlayStation Vita."
---

<p>SDL_HINT_VITA_PVR_INIT – A variable controlling whether to perform PVR initialization on the PlayStation Vita.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VITA_PVR_INIT "SDL_VITA_PVR_INIT"</code></pre><h2>DESCRIPTION</h2>
<p>• &quot;0&quot;: Skip PVR initialization.</p>
<p>• &quot;1&quot;: Perform the normal PVR initialization. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
