---
title: "SDL_HINT_KMSDRM_DEVICE_INDEX(3)"
name: "sdl_hint_kmsdrm_device_index"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_kmsdrm_device_index/"
description: "SDL_HINT_KMSDRM_DEVICE_INDEX – A variable that controls what KMSDRM device to use."
---

<p>SDL_HINT_KMSDRM_DEVICE_INDEX – A variable that controls what KMSDRM device to use.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_KMSDRM_DEVICE_INDEX "SDL_KMSDRM_DEVICE_INDEX"</code></pre><h2>DESCRIPTION</h2>
<p>SDL might open something like &quot;/dev/dri/cardNN&quot; to access KMSDRM functionality, where &quot;NN&quot; is a device index number. SDL makes a guess at the best index to use (usually zero), but the app or user can set this hint to a number between 0 and 99 to force selection.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
