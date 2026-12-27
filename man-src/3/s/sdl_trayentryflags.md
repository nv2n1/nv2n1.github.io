---
title: "SDL_TrayEntryFlags(3)"
name: "sdl_trayentryflags"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_trayentryflags/"
description: "SDL_TrayEntryFlags – Flags that control the creation of system tray entries."
---

<p>SDL_TrayEntryFlags – Flags that control the creation of system tray entries.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_tray.h&gt;
typedef Uint32 SDL_TrayEntryFlags;
#define SDL_TRAYENTRY_BUTTON      0x00000001u /**&lt; Make the entry a simple button. Required. */
#define SDL_TRAYENTRY_CHECKBOX    0x00000002u /**&lt; Make the entry a checkbox. Required. */
#define SDL_TRAYENTRY_SUBMENU     0x00000004u /**&lt; Prepare the entry to have a submenu. Required */
#define SDL_TRAYENTRY_DISABLED    0x80000000u /**&lt; Make the entry disabled. Optional. */
#define SDL_TRAYENTRY_CHECKED     0x40000000u /**&lt; Make the entry checked. This is valid only for checkboxes. Optional. */</code></pre><h2>DESCRIPTION</h2>
<p>Some of these flags are required; exactly one of them must be specified at the time a tray entry is created. Other flags are optional; zero or more of those can be OR'ed together with the required flag.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_InsertTrayEntryAt</b>(3)</p>
