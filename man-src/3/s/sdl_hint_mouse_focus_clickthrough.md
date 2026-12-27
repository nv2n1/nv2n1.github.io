---
title: "SDL_HINT_MOUSE_FOCUS_CLICKTHROUGH(3)"
name: "sdl_hint_mouse_focus_clickthrough"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_mouse_focus_clickthrough/"
description: "SDL_HINT_MOUSE_FOCUS_CLICKTHROUGH – Allow mouse click events when clicking to focus an SDL window."
---

<p>SDL_HINT_MOUSE_FOCUS_CLICKTHROUGH – Allow mouse click events when clicking to focus an SDL window.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_MOUSE_FOCUS_CLICKTHROUGH "SDL_MOUSE_FOCUS_CLICKTHROUGH"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Ignore mouse clicks that activate a window. (default)</p>
<p>• &quot;1&quot;: Generate events for mouse clicks that activate a window.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
