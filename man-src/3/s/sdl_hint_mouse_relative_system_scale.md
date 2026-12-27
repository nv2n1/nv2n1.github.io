---
title: "SDL_HINT_MOUSE_RELATIVE_SYSTEM_SCALE(3)"
name: "sdl_hint_mouse_relative_system_scale"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_mouse_relative_system_scale/"
description: "SDL_HINT_MOUSE_RELATIVE_SYSTEM_SCALE – A variable controlling whether the system mouse acceleration curve is used for relative mouse motion."
---

<p>SDL_HINT_MOUSE_RELATIVE_SYSTEM_SCALE – A variable controlling whether the system mouse acceleration curve is used for relative mouse motion.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_MOUSE_RELATIVE_SYSTEM_SCALE "SDL_MOUSE_RELATIVE_SYSTEM_SCALE"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Relative mouse motion will be unscaled. (default)</p>
<p>• &quot;1&quot;: Relative mouse motion will be scaled using the system mouse acceleration curve.</p>
<p>If <b>SDL_HINT_MOUSE_RELATIVE_SPEED_SCALE</b> is set, that will be applied after system speed scale.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
