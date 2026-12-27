---
title: "SDL_HINT_AUTO_UPDATE_SENSORS(3)"
name: "sdl_hint_auto_update_sensors"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_auto_update_sensors/"
description: "SDL_HINT_AUTO_UPDATE_SENSORS – A variable controlling whether SDL updates sensor state when getting input events."
---

<p>SDL_HINT_AUTO_UPDATE_SENSORS – A variable controlling whether SDL updates sensor state when getting input events.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_AUTO_UPDATE_SENSORS "SDL_AUTO_UPDATE_SENSORS"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: You'll call <b>SDL_UpdateSensors</b>() manually.</p>
<p>• &quot;1&quot;: SDL will automatically call <b>SDL_UpdateSensors</b>(). (default)</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
