---
title: "SDL_HINT_WINDOW_ALLOW_TOPMOST(3)"
name: "sdl_hint_window_allow_topmost"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_window_allow_topmost/"
description: "SDL_HINT_WINDOW_ALLOW_TOPMOST – If set to \"0\" then never set the top-most flag on an SDL Window even if the application requests it."
---

<p>SDL_HINT_WINDOW_ALLOW_TOPMOST – If set to &quot;0&quot; then never set the top-most flag on an SDL Window even if the application requests it.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_WINDOW_ALLOW_TOPMOST "SDL_WINDOW_ALLOW_TOPMOST"</code></pre><h2>DESCRIPTION</h2>
<p>This is a debugging aid for developers and not expected to be used by end users.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: don't allow topmost</p>
<p>• &quot;1&quot;: allow topmost (default)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
