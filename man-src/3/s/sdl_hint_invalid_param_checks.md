---
title: "SDL_HINT_INVALID_PARAM_CHECKS(3)"
name: "sdl_hint_invalid_param_checks"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_invalid_param_checks/"
description: "SDL_HINT_INVALID_PARAM_CHECKS – Set the level of checking for invalid parameters passed to SDL functions."
---

<p>SDL_HINT_INVALID_PARAM_CHECKS – Set the level of checking for invalid parameters passed to SDL functions.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_INVALID_PARAM_CHECKS "SDL_INVALID_PARAM_CHECKS"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;1&quot;: Enable fast parameter error checking, e.g. quick NULL checks, etc.</p>
<p>• &quot;2&quot;: Enable full parameter error checking, e.g. validating objects are the correct type, etc. (default)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.4.0.</p>
