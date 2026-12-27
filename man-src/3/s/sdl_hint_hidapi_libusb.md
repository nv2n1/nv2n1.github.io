---
title: "SDL_HINT_HIDAPI_LIBUSB(3)"
name: "sdl_hint_hidapi_libusb"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_hidapi_libusb/"
description: "SDL_HINT_HIDAPI_LIBUSB – A variable to control whether HIDAPI uses libusb for device access."
---

<p>SDL_HINT_HIDAPI_LIBUSB – A variable to control whether HIDAPI uses libusb for device access.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_HIDAPI_LIBUSB "SDL_HIDAPI_LIBUSB"</code></pre><h2>DESCRIPTION</h2>
<p>By default libusb will only be used for a few devices that require direct USB access, and this can be controlled with <b>SDL_HINT_HIDAPI_LIBUSB_WHITELIST</b>.</p>
<p>The variable can be set to the following values:</p>
<p>• &quot;0&quot;: HIDAPI will not use libusb for device access.</p>
<p>• &quot;1&quot;: HIDAPI will use libusb for device access if available. (default)</p>
<p>This hint should be set before SDL is initialized.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
