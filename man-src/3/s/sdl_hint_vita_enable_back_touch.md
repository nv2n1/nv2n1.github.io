---
title: "SDL_HINT_VITA_ENABLE_BACK_TOUCH(3)"
name: "sdl_hint_vita_enable_back_touch"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_vita_enable_back_touch/"
description: "SDL_HINT_VITA_ENABLE_BACK_TOUCH – A variable controlling whether touch should be enabled on the back panel of the PlayStation Vita."
---

<p>SDL_HINT_VITA_ENABLE_BACK_TOUCH – A variable controlling whether touch should be enabled on the back panel of the PlayStation Vita.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VITA_ENABLE_BACK_TOUCH "SDL_VITA_ENABLE_BACK_TOUCH"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Disable touch on the back panel.</p>
<p>• &quot;1&quot;: Enable touch on the back panel. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
