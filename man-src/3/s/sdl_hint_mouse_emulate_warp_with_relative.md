---
title: "SDL_HINT_MOUSE_EMULATE_WARP_WITH_RELATIVE(3)"
name: "sdl_hint_mouse_emulate_warp_with_relative"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_mouse_emulate_warp_with_relative/"
description: "SDL_HINT_MOUSE_EMULATE_WARP_WITH_RELATIVE – A variable controlling whether warping a hidden mouse cursor will activate relative mouse mode."
---

<p>SDL_HINT_MOUSE_EMULATE_WARP_WITH_RELATIVE – A variable controlling whether warping a hidden mouse cursor will activate relative mouse mode.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_MOUSE_EMULATE_WARP_WITH_RELATIVE "SDL_MOUSE_EMULATE_WARP_WITH_RELATIVE"</code></pre><h2>DESCRIPTION</h2>
<p>When this hint is set, the mouse cursor is hidden, and multiple warps to the window center occur within a short time period, SDL will emulate mouse warps using relative mouse mode. This can provide smoother and more reliable mouse motion for some older games, which continuously calculate the distance traveled by the mouse pointer and warp it back to the center of the window, rather than using relative mouse motion.</p>
<p>Note that relative mouse mode may have different mouse acceleration behavior than pointer warps.</p>
<p>If your application needs to repeatedly warp the hidden mouse cursor at a high-frequency for other purposes, it should disable this hint.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Attempts to warp the mouse will always be made.</p>
<p>• &quot;1&quot;: Some mouse warps will be emulated by forcing relative mouse mode. (default)</p>
<p>If not set, this is automatically enabled unless an application uses relative mouse mode directly.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
