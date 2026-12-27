---
title: "SDL_HINT_JOYSTICK_HIDAPI_PS4_REPORT_INTERVAL(3)"
name: "sdl_hint_joystick_hidapi_ps4_report_interval"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_hidapi_ps4_report_interval/"
description: "SDL_HINT_JOYSTICK_HIDAPI_PS4_REPORT_INTERVAL – A variable controlling the update rate of the PS4 controller over Bluetooth when using the HIDAPI driver."
---

<p>SDL_HINT_JOYSTICK_HIDAPI_PS4_REPORT_INTERVAL – A variable controlling the update rate of the PS4 controller over Bluetooth when using the HIDAPI driver.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_HIDAPI_PS4_REPORT_INTERVAL "SDL_JOYSTICK_HIDAPI_PS4_REPORT_INTERVAL"</code></pre><h2>DESCRIPTION</h2>
<p>This defaults to 4 ms, to match the behavior over USB, and to be more friendly to other Bluetooth devices and older Bluetooth hardware on the computer. It can be set to &quot;1&quot; (1000Hz), &quot;2&quot; (500Hz) and &quot;4&quot; (250Hz)</p>
<p>This hint can be set anytime, but only takes effect when extended input reports are enabled.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
