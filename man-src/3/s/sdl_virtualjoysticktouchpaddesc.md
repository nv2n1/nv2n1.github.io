---
title: "SDL_VirtualJoystickTouchpadDesc(3)"
name: "sdl_virtualjoysticktouchpaddesc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_virtualjoysticktouchpaddesc/"
description: "SDL_VirtualJoystickTouchpadDesc – The structure that describes a virtual joystick touchpad."
---

<p>SDL_VirtualJoystickTouchpadDesc – The structure that describes a virtual joystick touchpad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
typedef struct SDL_VirtualJoystickTouchpadDesc
{
    Uint16 nfingers;    /**&lt; the number of simultaneous fingers on this touchpad */
    Uint16 padding[3];
} SDL_VirtualJoystickTouchpadDesc;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_VirtualJoystickDesc</b>(3type)</p>
