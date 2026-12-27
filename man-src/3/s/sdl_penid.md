---
title: "SDL_PenID(3)"
name: "sdl_penid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_penid/"
description: "SDL_PenID – SDL pen instance IDs."
---

<p>SDL_PenID – SDL pen instance IDs.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_pen.h&gt;
typedef Uint32 SDL_PenID;</code></pre><h2>DESCRIPTION</h2>
<p>Zero is used to signify an invalid/null device.</p>
<p>These show up in pen events when SDL sees input from them. They remain consistent as long as SDL can recognize a tool to be the same pen; but if a pen's digitizer table is physically detached from the computer, it might get a new ID when reconnected, as SDL won't know it's the same device.</p>
<p>These IDs are only stable within a single run of a program; the next time a program is run, the pen's ID will likely be different, even if the hardware hasn't been disconnected, etc.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
