---
title: "SDL_HINT_HIDAPI_ENUMERATE_ONLY_CONTROLLERS(3)"
name: "sdl_hint_hidapi_enumerate_only_controllers"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_hidapi_enumerate_only_controllers/"
description: "SDL_HINT_HIDAPI_ENUMERATE_ONLY_CONTROLLERS – A variable to control whether SDL_hid_enumerate() enumerates all HID devices or only controllers."
---

<p>SDL_HINT_HIDAPI_ENUMERATE_ONLY_CONTROLLERS – A variable to control whether <b>SDL_hid_enumerate</b>() enumerates all HID devices or only controllers.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_HIDAPI_ENUMERATE_ONLY_CONTROLLERS "SDL_HIDAPI_ENUMERATE_ONLY_CONTROLLERS"</code></pre><h2>DESCRIPTION</h2>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: <b>SDL_hid_enumerate</b>() will enumerate all HID devices.</p>
<p>• &quot;1&quot;: <b>SDL_hid_enumerate</b>() will only enumerate controllers. (default)</p>
<p>By default SDL will only enumerate controllers, to reduce risk of hanging or crashing on devices with bad drivers and avoiding macOS keyboard capture permission prompts.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
