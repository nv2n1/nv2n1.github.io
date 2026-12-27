---
title: "SDL_HINT_JOYSTICK_LINUX_DIGITAL_HATS(3)"
name: "sdl_hint_joystick_linux_digital_hats"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_linux_digital_hats/"
description: "SDL_HINT_JOYSTICK_LINUX_DIGITAL_HATS – A variable controlling whether joysticks on Linux will always treat 'hat' axis inputs (ABS_HAT0X - ABS_HAT3Y) as 8-way digital hats without checking whether they may be analog."
---

<p>SDL_HINT_JOYSTICK_LINUX_DIGITAL_HATS – A variable controlling whether joysticks on Linux will always treat 'hat' axis inputs (ABS_HAT0X - ABS_HAT3Y) as 8-way digital hats without checking whether they may be analog.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_LINUX_DIGITAL_HATS "SDL_JOYSTICK_LINUX_DIGITAL_HATS"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Only map hat axis inputs to digital hat outputs if the input axes appear to actually be digital. (default)</p>
<p>• &quot;1&quot;: Always handle the input axes numbered ABS_HAT0X to ABS_HAT3Y as digital hats.</p>
<p>This hint should be set before a controller is opened.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
