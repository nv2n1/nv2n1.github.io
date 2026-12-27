---
title: "SDL_AudioDeviceEvent(3)"
name: "sdl_audiodeviceevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_audiodeviceevent/"
description: "SDL_AudioDeviceEvent – Audio device event structure (event.adevice.*)"
---

<p>SDL_AudioDeviceEvent – Audio device event structure (event.adevice.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_AudioDeviceEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_AUDIO_DEVICE_ADDED, or SDL_EVENT_AUDIO_DEVICE_REMOVED, or SDL_EVENT_AUDIO_DEVICE_FORMAT_CHANGED */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_AudioDeviceID which;       /**&lt; SDL_AudioDeviceID for the device being added or removed or changing */
    bool recording; /**&lt; false if a playback device, true if a recording device. */
    Uint8 padding1;
    Uint8 padding2;
    Uint8 padding3;
} SDL_AudioDeviceEvent;</code></pre><h2>DESCRIPTION</h2>
<p>Note that SDL will send a <b>SDL_EVENT_AUDIO_DEVICE_ADDED</b> event for every device it discovers during initialization. After that, this event will only arrive when a device is hotplugged during the program's run.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
