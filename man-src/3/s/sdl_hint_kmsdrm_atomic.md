---
title: "SDL_HINT_KMSDRM_ATOMIC(3)"
name: "sdl_hint_kmsdrm_atomic"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_kmsdrm_atomic/"
description: "SDL_HINT_KMSDRM_ATOMIC – A variable that controls whether KMSDRM will use \"atomic\" functionality."
---

<p>SDL_HINT_KMSDRM_ATOMIC – A variable that controls whether KMSDRM will use &quot;atomic&quot; functionality.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_KMSDRM_ATOMIC "SDL_KMSDRM_ATOMIC"</code></pre><h2>DESCRIPTION</h2>
<p>The KMSDRM backend can use atomic commits, if both DRM_CLIENT_CAP_ATOMIC and DRM_CLIENT_CAP_UNIVERSAL_PLANES is supported by the system. As of SDL 3.4.0, it will favor this functionality, but in case this doesn't work well on a given system or other surprises, this hint can be used to disable it.</p>
<p>This hint can not enable the functionality if it isn't available.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: SDL will not use the KMSDRM &quot;atomic&quot; functionality.</p>
<p>• &quot;1&quot;: SDL will allow usage of the KMSDRM &quot;atomic&quot; functionality. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.0.</p>
