---
title: "SDL_Storage(3)"
name: "sdl_storage"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_storage/"
description: "SDL_Storage – An abstract interface for filesystem access."
---

<p>SDL_Storage – An abstract interface for filesystem access.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_storage.h&gt;
typedef struct SDL_Storage SDL_Storage;</code></pre><h2>DESCRIPTION</h2>
<p>This is an opaque datatype. One can create this object using standard SDL functions like <b>SDL_OpenTitleStorage</b> or <b>SDL_OpenUserStorage</b>, etc, or create an object with a custom implementation using <b>SDL_OpenStorage</b>.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
