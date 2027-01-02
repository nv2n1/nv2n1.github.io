---
title: "SDL_MIXER_VERSION_ATLEAST(3)"
name: "sdl_mixer_version_atleast"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_mixer_version_atleast/"
description: "SDL_MIXER_VERSION_ATLEAST – This macro will evaluate to true if compiled with SDL_mixer at least X.Y.Z."
---

<p>SDL_MIXER_VERSION_ATLEAST – This macro will evaluate to true if compiled with SDL_mixer at least X.Y.Z.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
#define SDL_MIXER_VERSION_ATLEAST(X, Y, Z) \
    ((SDL_MIXER_MAJOR_VERSION &gt;= X) &amp;&amp; \
     (SDL_MIXER_MAJOR_VERSION &gt; X || SDL_MIXER_MINOR_VERSION &gt;= Y) &amp;&amp; \
     (SDL_MIXER_MAJOR_VERSION &gt; X || SDL_MIXER_MINOR_VERSION &gt; Y || SDL_MIXER_MICRO_VERSION &gt;= Z))</code></pre><h2>AVAILABILITY</h2>
<p>This macro is available since SDL_mixer 3.0.0.</p>
