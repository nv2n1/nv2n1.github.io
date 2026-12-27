---
title: "SDL_GUID(3)"
name: "sdl_guid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_guid/"
description: "SDL_GUID – An SDL_GUID is a 128-bit identifier for an input device that identifies that device across runs of SDL programs on the same platform."
---

<p>SDL_GUID – An <b>SDL_GUID</b> is a 128-bit identifier for an input device that identifies that device across runs of SDL programs on the same platform.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_guid.h&gt;
typedef struct SDL_GUID {
    Uint8 data[16];
} SDL_GUID;</code></pre><h2>DESCRIPTION</h2>
<p>If the device is detached and then re-attached to a different port, or if the base system is rebooted, the device should still report the same GUID.</p>
<p>GUIDs are as precise as possible but are not guaranteed to distinguish physically distinct but equivalent devices. For example, two game controllers from the same vendor with the same product ID and revision may have the same GUID.</p>
<p>GUIDs may be platform-dependent (i.e., the same device may report different GUIDs on different operating systems).</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
