---
title: "SDL_HINT_VITA_MODULE_PATH(3)"
name: "sdl_hint_vita_module_path"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_vita_module_path/"
description: "SDL_HINT_VITA_MODULE_PATH – A variable controlling the module path on the PlayStation Vita."
---

<p>SDL_HINT_VITA_MODULE_PATH – A variable controlling the module path on the PlayStation Vita.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VITA_MODULE_PATH "SDL_VITA_MODULE_PATH"</code></pre><h2>DESCRIPTION</h2>
<p>This hint defaults to &quot;app0:module&quot;</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
