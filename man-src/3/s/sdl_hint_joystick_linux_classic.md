---
title: "SDL_HINT_JOYSTICK_LINUX_CLASSIC(3)"
name: "sdl_hint_joystick_linux_classic"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_linux_classic/"
description: "SDL_HINT_JOYSTICK_LINUX_CLASSIC – A variable controlling whether to use the classic /dev/input/js joystick interface or the newer /dev/input/event joystick interface on Linux."
---

<p>SDL_HINT_JOYSTICK_LINUX_CLASSIC – A variable controlling whether to use the classic <i></i>/dev/input/js<i> joystick interface or the newer /dev/input/event</i> joystick interface on Linux.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_LINUX_CLASSIC "SDL_JOYSTICK_LINUX_CLASSIC"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Use /dev/input/event* (default)</p>
<p>• &quot;1&quot;: Use /dev/input/js*</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
