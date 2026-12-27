---
title: "SDL_HINT_ANDROID_TRAP_BACK_BUTTON(3)"
name: "sdl_hint_android_trap_back_button"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_android_trap_back_button/"
description: "SDL_HINT_ANDROID_TRAP_BACK_BUTTON – A variable to control whether we trap the Android back button to handle it manually."
---

<p>SDL_HINT_ANDROID_TRAP_BACK_BUTTON – A variable to control whether we trap the Android back button to handle it manually.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_ANDROID_TRAP_BACK_BUTTON "SDL_ANDROID_TRAP_BACK_BUTTON"</code></pre><h2>DESCRIPTION</h2>
<p>This is necessary for the right mouse button to work on some Android devices, or to be able to trap the back button for use in your code reliably. If this hint is true, the back button will show up as an <b>SDL_EVENT_KEY_DOWN</b> / <b>SDL_EVENT_KEY_UP</b> pair with a keycode of <b>SDL_SCANCODE_AC_BACK</b>.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: Back button will be handled as usual for system. (default)</p>
<p>• &quot;1&quot;: Back button will be trapped, allowing you to handle the key press manually. (This will also let right mouse click work on systems where the right mouse button functions as back.)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
