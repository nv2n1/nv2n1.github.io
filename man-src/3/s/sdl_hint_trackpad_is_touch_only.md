---
title: "SDL_HINT_TRACKPAD_IS_TOUCH_ONLY(3)"
name: "sdl_hint_trackpad_is_touch_only"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_trackpad_is_touch_only/"
description: "SDL_HINT_TRACKPAD_IS_TOUCH_ONLY – A variable controlling whether trackpads should be treated as touch devices."
---

<p>SDL_HINT_TRACKPAD_IS_TOUCH_ONLY – A variable controlling whether trackpads should be treated as touch devices.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_TRACKPAD_IS_TOUCH_ONLY "SDL_TRACKPAD_IS_TOUCH_ONLY"</code></pre><h2>DESCRIPTION</h2>
<p>On macOS (and possibly other platforms in the future), SDL will report touches on a trackpad as mouse input, which is generally what users expect from this device; however, these are often actually full multitouch-capable touch devices, so it might be preferable to some apps to treat them as such.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Trackpad will send mouse events. (default)</p>
<p>• &quot;1&quot;: Trackpad will send touch events.</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
