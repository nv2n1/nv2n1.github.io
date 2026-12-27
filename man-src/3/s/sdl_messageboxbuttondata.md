---
title: "SDL_MessageBoxButtonData(3)"
name: "sdl_messageboxbuttondata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_messageboxbuttondata/"
description: "SDL_MessageBoxButtonData – Individual button data."
---

<p>SDL_MessageBoxButtonData – Individual button data.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_messagebox.h&gt;
typedef struct SDL_MessageBoxButtonData
{
    SDL_MessageBoxButtonFlags flags;
    int buttonID;       /**&lt; User defined button id (value returned via SDL_ShowMessageBox) */
    const char *text;   /**&lt; The UTF-8 button text */
} SDL_MessageBoxButtonData;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
