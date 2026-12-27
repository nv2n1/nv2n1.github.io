---
title: "SDL_HINT_JOYSTICK_MFI(3)"
name: "sdl_hint_joystick_mfi"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_mfi/"
description: "SDL_HINT_JOYSTICK_MFI – A variable controlling whether GCController should be used for controller handling."
---

<p>SDL_HINT_JOYSTICK_MFI – A variable controlling whether GCController should be used for controller handling.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_MFI "SDL_JOYSTICK_MFI"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: GCController is not used.</p>
<p>• &quot;1&quot;: GCController is used. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
