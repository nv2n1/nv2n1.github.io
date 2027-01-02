---
title: "SDL_NET_VERSION_ATLEAST(3)"
name: "sdl_net_version_atleast"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_net_version_atleast/"
description: "SDL_NET_VERSION_ATLEAST – This macro will evaluate to true if compiled with SDL_net at least X.Y.Z."
---

<p>SDL_NET_VERSION_ATLEAST – This macro will evaluate to true if compiled with SDL_net at least X.Y.Z.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
#define SDL_NET_VERSION_ATLEAST(X, Y, Z) \
    ((SDL_NET_MAJOR_VERSION &gt;= X) &amp;&amp; \
     (SDL_NET_MAJOR_VERSION &gt; X || SDL_NET_MINOR_VERSION &gt;= Y) &amp;&amp; \
     (SDL_NET_MAJOR_VERSION &gt; X || SDL_NET_MINOR_VERSION &gt; Y || SDL_NET_MICRO_VERSION &gt;= Z))</code></pre><h2>AVAILABILITY</h2>
<p>This macro is available since SDL_net 3.0.0.</p>
