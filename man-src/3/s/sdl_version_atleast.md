---
title: "SDL_VERSION_ATLEAST(3)"
name: "sdl_version_atleast"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_version_atleast/"
description: "SDL_VERSION_ATLEAST – This macro will evaluate to true if compiled with SDL at least X.Y.Z."
---

<p>SDL_VERSION_ATLEAST – This macro will evaluate to true if compiled with SDL at least X.Y.Z.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_version.h&gt;
#define SDL_VERSION_ATLEAST(X, Y, Z) \
    (SDL_VERSION &gt;= SDL_VERSIONNUM(X, Y, Z))</code></pre><h2>THREAD SAFETY</h2>
<p>It is safe to call this macro from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
