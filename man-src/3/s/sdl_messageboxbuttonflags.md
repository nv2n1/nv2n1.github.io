---
title: "SDL_MessageBoxButtonFlags(3)"
name: "sdl_messageboxbuttonflags"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_messageboxbuttonflags/"
description: "SDL_MessageBoxButtonFlags – SDL_MessageBoxButtonData flags."
---

<p>SDL_MessageBoxButtonFlags – <b>SDL_MessageBoxButtonData</b> flags.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_messagebox.h&gt;
typedef Uint32 SDL_MessageBoxButtonFlags;
#define SDL_MESSAGEBOX_BUTTON_RETURNKEY_DEFAULT 0x00000001u /**&lt; Marks the default button when return is hit */
#define SDL_MESSAGEBOX_BUTTON_ESCAPEKEY_DEFAULT 0x00000002u /**&lt; Marks the default button when escape is hit */</code></pre><h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
