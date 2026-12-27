---
title: "SDL_RenderEvent(3)"
name: "sdl_renderevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_renderevent/"
description: "SDL_RenderEvent – Renderer event structure (event.render.*)"
---

<p>SDL_RenderEvent – Renderer event structure (event.render.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_RenderEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_RENDER_TARGETS_RESET, SDL_EVENT_RENDER_DEVICE_RESET, SDL_EVENT_RENDER_DEVICE_LOST */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_WindowID windowID; /**&lt; The window containing the renderer in question. */
} SDL_RenderEvent;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
