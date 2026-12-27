---
title: "SDL_HINT_JOYSTICK_IOKIT(3)"
name: "sdl_hint_joystick_iokit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_iokit/"
description: "SDL_HINT_JOYSTICK_IOKIT – A variable controlling whether IOKit should be used for controller handling."
---

<p>SDL_HINT_JOYSTICK_IOKIT – A variable controlling whether IOKit should be used for controller handling.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_IOKIT "SDL_JOYSTICK_IOKIT"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: IOKit is not used.</p>
<p>• &quot;1&quot;: IOKit is used. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
