---
title: "SDL_MessageBoxColorType(3)"
name: "sdl_messageboxcolortype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_messageboxcolortype/"
description: "SDL_MessageBoxColorType – An enumeration of indices inside the colors array of SDL_MessageBoxColorScheme."
---

<p>SDL_MessageBoxColorType – An enumeration of indices inside the colors array of <b>SDL_MessageBoxColorScheme</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_messagebox.h&gt;
typedef enum SDL_MessageBoxColorType
{
    SDL_MESSAGEBOX_COLOR_BACKGROUND,
    SDL_MESSAGEBOX_COLOR_TEXT,
    SDL_MESSAGEBOX_COLOR_BUTTON_BORDER,
    SDL_MESSAGEBOX_COLOR_BUTTON_BACKGROUND,
    SDL_MESSAGEBOX_COLOR_BUTTON_SELECTED,
    SDL_MESSAGEBOX_COLOR_COUNT                    /**&lt; Size of the colors array of SDL_MessageBoxColorScheme. */
} SDL_MessageBoxColorType;</code></pre>
