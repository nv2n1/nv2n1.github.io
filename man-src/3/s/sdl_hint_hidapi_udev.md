---
title: "SDL_HINT_HIDAPI_UDEV(3)"
name: "sdl_hint_hidapi_udev"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_hidapi_udev/"
description: "SDL_HINT_HIDAPI_UDEV – A variable to control whether HIDAPI uses udev for device detection."
---

<p>SDL_HINT_HIDAPI_UDEV – A variable to control whether HIDAPI uses udev for device detection.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_HIDAPI_UDEV "SDL_HIDAPI_UDEV"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: HIDAPI will poll for device changes.</p>
<p>• &quot;1&quot;: HIDAPI will use udev for device detection. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
