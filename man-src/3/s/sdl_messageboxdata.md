---
title: "SDL_MessageBoxData(3)"
name: "sdl_messageboxdata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_messageboxdata/"
description: "SDL_MessageBoxData – MessageBox structure containing title, text, window, etc."
---

<p>SDL_MessageBoxData – MessageBox structure containing title, text, window, etc.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_messagebox.h&gt;
typedef struct SDL_MessageBoxData
{
    SDL_MessageBoxFlags flags;
    SDL_Window *window;                 /**&lt; Parent window, can be NULL */
    const char *title;                  /**&lt; UTF-8 title */
    const char *message;                /**&lt; UTF-8 message text */
    int numbuttons;
    const SDL_MessageBoxButtonData *buttons;
    const SDL_MessageBoxColorScheme *colorScheme;   /**&lt; SDL_MessageBoxColorScheme, can be NULL to use system settings */
} SDL_MessageBoxData;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
