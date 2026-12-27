---
title: "SDL_TextInputEvent(3)"
name: "sdl_textinputevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_textinputevent/"
description: "SDL_TextInputEvent – Keyboard text input event structure (event.text.*)"
---

<p>SDL_TextInputEvent – Keyboard text input event structure (event.text.*)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef struct SDL_TextInputEvent
{
    SDL_EventType type; /**&lt; SDL_EVENT_TEXT_INPUT */
    Uint32 reserved;
    Uint64 timestamp;   /**&lt; In nanoseconds, populated using SDL_GetTicksNS() */
    SDL_WindowID windowID; /**&lt; The window with keyboard focus, if any */
    const char *text;   /**&lt; The input text, UTF-8 encoded */
} SDL_TextInputEvent;</code></pre><h2>DESCRIPTION</h2>
<p>This event will never be delivered unless text input is enabled by calling <b>SDL_StartTextInput</b>(). Text input is disabled by default!</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_StartTextInput</b>(3), <b>SDL_StopTextInput</b>(3)</p>
