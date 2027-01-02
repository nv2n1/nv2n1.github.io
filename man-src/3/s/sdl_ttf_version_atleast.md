---
title: "SDL_TTF_VERSION_ATLEAST(3)"
name: "sdl_ttf_version_atleast"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_ttf_version_atleast/"
description: "SDL_TTF_VERSION_ATLEAST – This macro will evaluate to true if compiled with SDL_ttf at least X.Y.Z."
---

<p>SDL_TTF_VERSION_ATLEAST – This macro will evaluate to true if compiled with SDL_ttf at least X.Y.Z.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
#define SDL_TTF_VERSION_ATLEAST(X, Y, Z) .BI ((SDL_TTF_MAJOR_VERSION&gt;=X)&amp;&amp;.BI     (SDL_TTF_MAJOR_VERSION &gt; X || SDL_TTF_MINOR_VERSION &gt;= Y) &amp;&amp; .BI (SDL_TTF_MAJOR_VERSION&gt;X||SDL_TTF_MINOR_VERSION&gt;Y||SDL_TTF_MICRO_VERSION&gt;=Z))</code></pre>
