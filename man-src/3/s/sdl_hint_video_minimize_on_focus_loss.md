---
title: "SDL_HINT_VIDEO_MINIMIZE_ON_FOCUS_LOSS(3)"
name: "sdl_hint_video_minimize_on_focus_loss"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_video_minimize_on_focus_loss/"
description: "SDL_HINT_VIDEO_MINIMIZE_ON_FOCUS_LOSS – A variable controlling whether fullscreen windows are minimized when they lose focus."
---

<p>SDL_HINT_VIDEO_MINIMIZE_ON_FOCUS_LOSS – A variable controlling whether fullscreen windows are minimized when they lose focus.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_VIDEO_MINIMIZE_ON_FOCUS_LOSS "SDL_VIDEO_MINIMIZE_ON_FOCUS_LOSS"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Fullscreen windows will not be minimized when they lose focus.</p>
<p>• &quot;1&quot;: Fullscreen windows are minimized when they lose focus.</p>
<p>• &quot;auto&quot;: Fullscreen windows are minimized when they lose focus if they use exclusive fullscreen modes, so the desktop video mode is restored. (default)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
