---
title: "SDL_TouchDeviceType(3)"
name: "sdl_touchdevicetype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_touchdevicetype/"
description: "SDL_TouchDeviceType – An enum that describes the type of a touch device."
---

<p>SDL_TouchDeviceType – An enum that describes the type of a touch device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_touch.h&gt;
typedef enum SDL_TouchDeviceType
{
    SDL_TOUCH_DEVICE_INVALID = -1,
    SDL_TOUCH_DEVICE_DIRECT,            /**&lt; touch screen with window-relative coordinates */
    SDL_TOUCH_DEVICE_INDIRECT_ABSOLUTE, /**&lt; trackpad with absolute device coordinates */
    SDL_TOUCH_DEVICE_INDIRECT_RELATIVE  /**&lt; trackpad with screen cursor-relative coordinates */
} SDL_TouchDeviceType;</code></pre><h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
