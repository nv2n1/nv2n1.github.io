---
title: "SDL_HINT_VITA_RESOLUTION(3)"
name: "sdl_hint_vita_resolution"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_vita_resolution/"
description: "SDL_HINT_VITA_RESOLUTION – A variable overriding the resolution reported on the PlayStation Vita."
---

<p>SDL_HINT_VITA_RESOLUTION – A variable overriding the resolution reported on the PlayStation Vita.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VITA_RESOLUTION "SDL_VITA_RESOLUTION"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;544&quot;: 544p (default)</p>
<p>• &quot;720&quot;: 725p for PSTV</p>
<p>• &quot;1080&quot;: 1088i for PSTV</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
