---
title: "SDL_HINT_JOYSTICK_ENHANCED_REPORTS(3)"
name: "sdl_hint_joystick_enhanced_reports"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_joystick_enhanced_reports/"
description: "SDL_HINT_JOYSTICK_ENHANCED_REPORTS – A variable controlling whether enhanced reports should be used for controllers when using the HIDAPI driver."
---

<p>SDL_HINT_JOYSTICK_ENHANCED_REPORTS – A variable controlling whether enhanced reports should be used for controllers when using the HIDAPI driver.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_JOYSTICK_ENHANCED_REPORTS "SDL_JOYSTICK_ENHANCED_REPORTS"</code></pre><h2>DESCRIPTION</h2>
<p>Enhanced reports allow rumble and effects on Bluetooth PlayStation controllers and gyro on Nintendo Switch controllers, but break Windows DirectInput for other applications that don't use SDL.</p>
<p>Once enhanced reports are enabled, they can't be disabled on PlayStation controllers without power cycling the controller.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: enhanced reports are not enabled.</p>
<p>• &quot;1&quot;: enhanced reports are enabled. (default)</p>
<p>• &quot;auto&quot;: enhanced features are advertised to the application, but SDL doesn't change the controller report mode unless the application uses them.</p>
<p>This hint can be enabled anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
