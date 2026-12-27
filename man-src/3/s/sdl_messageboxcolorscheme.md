---
title: "SDL_MessageBoxColorScheme(3)"
name: "sdl_messageboxcolorscheme"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_messageboxcolorscheme/"
description: "SDL_MessageBoxColorScheme – A set of colors to use for message box dialogs"
---

<p>SDL_MessageBoxColorScheme – A set of colors to use for message box dialogs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_messagebox.h&gt;
typedef struct SDL_MessageBoxColorScheme
{
    SDL_MessageBoxColor colors[SDL_MESSAGEBOX_COLOR_COUNT];
} SDL_MessageBoxColorScheme;</code></pre><h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
