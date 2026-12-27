---
title: "SDL_FingerID(3)"
name: "sdl_fingerid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_fingerid/"
description: "SDL_FingerID – A unique ID for a single finger on a touch device."
---

<p>SDL_FingerID – A unique ID for a single finger on a touch device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_touch.h&gt;
typedef Uint64 SDL_FingerID;</code></pre><h2>DESCRIPTION</h2>
<p>This ID is valid for the time the finger (stylus, etc) is touching and will be unique for all fingers currently in contact, so this ID tracks the lifetime of a single continuous touch. This value may represent an index, a pointer, or some other unique ID, depending on the platform.</p>
<p>The value 0 is an invalid ID.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL 3.2.0.</p>
