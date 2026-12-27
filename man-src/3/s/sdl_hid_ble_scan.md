---
title: "SDL_hid_ble_scan(3)"
name: "sdl_hid_ble_scan"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hid_ble_scan/"
description: "SDL_hid_ble_scan – Start or stop a BLE scan on iOS and tvOS to pair Steam Controllers."
---

<p>SDL_hid_ble_scan – Start or stop a BLE scan on iOS and tvOS to pair Steam Controllers.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hidapi.h&gt;
void SDL_hid_ble_scan(bool active);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>active</i></dt> 
<dd>true to start the scan, false to stop the scan.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
