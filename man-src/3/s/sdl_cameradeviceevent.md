---
title: "SDL_CameraDeviceEvent(3)"
name: "sdl_cameradeviceevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_cameradeviceevent/"
description: "SDL_CameraDeviceEvent – Camera device event structure (event.cdevice.*)"
---

<p>SDL_CameraDeviceEvent – Camera device event structure (event.cdevice.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_CameraDeviceEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_CAMERA_DEVICE_ADDED, SDL_EVENT_CAMERA_DEVICE_REMOVED, SDL_EVENT_CAMERA_DEVICE_APPROVED, SDL_EVENT_CAMERA_DEVICE_DENIED */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_CameraID which;       /**&lt; SDL_CameraID for the device being added or removed or changing */
} SDL_CameraDeviceEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
