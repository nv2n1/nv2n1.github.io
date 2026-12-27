---
title: "SDL_hid_device_change_count(3)"
name: "sdl_hid_device_change_count"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hid_device_change_count/"
description: "SDL_hid_device_change_count – Check to see if devices may have been added or removed."
---

<p>SDL_hid_device_change_count – Check to see if devices may have been added or removed.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hidapi.h&gt;
Uint32 SDL_hid_device_change_count(void);</code></pre><h2>DESCRIPTION</h2>
<p>Enumerating the HID devices is an expensive operation, so you can call this to see if there have been any system device changes since the last call to this function. A change in the counter returned doesn't necessarily mean that anything has changed, but you can call <b>SDL_hid_enumerate</b>() to get an updated device list.</p>
<p>Calling this function for the first time may cause a thread or other system resource to be allocated to track device change notifications.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a change counter that is incremented with each potential device change, or 0 if device change detection isn't available.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_hid_enumerate</b>(3)</p>
