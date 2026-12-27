---
title: "SDL_HINT_ANDROID_ALLOW_RECREATE_ACTIVITY(3)"
name: "sdl_hint_android_allow_recreate_activity"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_android_allow_recreate_activity/"
description: "SDL_HINT_ANDROID_ALLOW_RECREATE_ACTIVITY – A variable to control whether the SDL activity is allowed to be re-created."
---

<p>SDL_HINT_ANDROID_ALLOW_RECREATE_ACTIVITY – A variable to control whether the SDL activity is allowed to be re-created.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_ANDROID_ALLOW_RECREATE_ACTIVITY "SDL_ANDROID_ALLOW_RECREATE_ACTIVITY"</code></pre><h2>DESCRIPTION</h2>
<p>If this hint is true, the activity can be recreated on demand by the OS, and Java static data and C++ static data remain with their current values. If this hint is false, then SDL will call exit() when you return from your main function and the application will be terminated and then started fresh each time.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: The application starts fresh at each launch. (default)</p>
<p>• &quot;1&quot;: The application activity can be recreated by the OS.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
