---
title: "SDL_MessageBoxFlags(3)"
name: "sdl_messageboxflags"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_messageboxflags/"
description: "SDL_MessageBoxFlags – Message box flags."
---

<p>SDL_MessageBoxFlags – Message box flags.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_messagebox.h&gt;
typedef Uint32 SDL_MessageBoxFlags;
#define SDL_MESSAGEBOX_ERROR                    0x00000010u /**&lt; error dialog */
#define SDL_MESSAGEBOX_WARNING                  0x00000020u /**&lt; warning dialog */
#define SDL_MESSAGEBOX_INFORMATION              0x00000040u /**&lt; informational dialog */
#define SDL_MESSAGEBOX_BUTTONS_LEFT_TO_RIGHT    0x00000080u /**&lt; buttons placed left to right */
#define SDL_MESSAGEBOX_BUTTONS_RIGHT_TO_LEFT    0x00000100u /**&lt; buttons placed right to left */</code></pre><h2>DESCRIPTION</h2>
<p>If supported will display warning icon, etc.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
