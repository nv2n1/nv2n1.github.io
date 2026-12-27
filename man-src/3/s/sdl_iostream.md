---
title: "SDL_IOStream(3)"
name: "sdl_iostream"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_iostream/"
description: "SDL_IOStream – The read/write operation structure."
---

<p>SDL_IOStream – The read/write operation structure.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_iostream.h&gt;
typedef struct SDL_IOStream SDL_IOStream;</code></pre><h2>DESCRIPTION</h2>
<p>This operates as an opaque handle. There are several APIs to create various types of I/O streams, or an app can supply an <b>SDL_IOStreamInterface</b> to <b>SDL_OpenIO</b>() to provide their own stream implementation behind this struct's abstract interface.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
