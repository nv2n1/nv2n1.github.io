---
title: "SDL_IMAGE_VERSION_ATLEAST(3)"
name: "sdl_image_version_atleast"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_image_version_atleast/"
description: "SDL_IMAGE_VERSION_ATLEAST – This macro will evaluate to true if compiled with SDL_image at least X.Y.Z."
---

<p>SDL_IMAGE_VERSION_ATLEAST – This macro will evaluate to true if compiled with SDL_image at least X.Y.Z.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_image/SDL_image.h&gt;
#define SDL_IMAGE_VERSION_ATLEAST(X, Y, Z) \
    ((SDL_IMAGE_MAJOR_VERSION &gt;= X) &amp;&amp; \
     (SDL_IMAGE_MAJOR_VERSION &gt; X || SDL_IMAGE_MINOR_VERSION &gt;= Y) &amp;&amp; \
     (SDL_IMAGE_MAJOR_VERSION &gt; X || SDL_IMAGE_MINOR_VERSION &gt; Y || SDL_IMAGE_MICRO_VERSION &gt;= Z))</code></pre>
