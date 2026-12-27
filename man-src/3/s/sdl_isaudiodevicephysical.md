---
title: "SDL_IsAudioDevicePhysical(3)"
name: "sdl_isaudiodevicephysical"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_isaudiodevicephysical/"
description: "SDL_IsAudioDevicePhysical – Determine if an audio device is physical (instead of logical)."
---

<p>SDL_IsAudioDevicePhysical – Determine if an audio device is physical (instead of logical).</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_audio.h&gt;
bool SDL_IsAudioDevicePhysical(SDL_AudioDeviceID devid);</code></pre><h2>DESCRIPTION</h2>
<p>An <b>SDL_AudioDeviceID</b> that represents physical hardware is a physical device; there is one for each piece of hardware that SDL can see. Logical devices are created by calling <b>SDL_OpenAudioDevice</b> or <b>SDL_OpenAudioDeviceStream</b>, and while each is associated with a physical device, there can be any number of logical devices on one physical device.</p>
<p>For the most part, logical and physical IDs are interchangeable--if you try to open a logical device, SDL understands to assign that effort to the underlying physical device, etc. However, it might be useful to know if an arbitrary device ID is physical or logical. This function reports which.</p>
<p>This function may return either true or false for invalid device IDs.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>devid</i></dt> 
<dd>the device ID to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if devid is a physical device, false if it is logical.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
