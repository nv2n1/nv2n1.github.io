---
title: "SDL_HINT_HIDAPI_LIBUSB_WHITELIST(3)"
name: "sdl_hint_hidapi_libusb_whitelist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_hidapi_libusb_whitelist/"
description: "SDL_HINT_HIDAPI_LIBUSB_WHITELIST – A variable to control whether HIDAPI uses libusb only for whitelisted devices."
---

<p>SDL_HINT_HIDAPI_LIBUSB_WHITELIST – A variable to control whether HIDAPI uses libusb only for whitelisted devices.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_HIDAPI_LIBUSB_WHITELIST "SDL_HIDAPI_LIBUSB_WHITELIST"</code></pre><h2>DESCRIPTION</h2>
<p>By default libusb will only be used for a few devices that require direct USB access.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: HIDAPI will use libusb for all device access.</p>
<p>• &quot;1&quot;: HIDAPI will use libusb only for whitelisted devices. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
