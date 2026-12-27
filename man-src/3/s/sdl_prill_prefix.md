---
title: "SDL_PRILL_PREFIX(3)"
name: "sdl_prill_prefix"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_prill_prefix/"
description: "SDL_PRILL_PREFIX – A printf-formatting string prefix for a long long value."
---

<p>SDL_PRILL_PREFIX – A printf-formatting string prefix for a <b>long long</b> value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_PRILL_PREFIX "ll"</code></pre><h2>DESCRIPTION</h2>
<p>This is just the prefix! You probably actually want <b>SDL_PRILLd</b>, <b>SDL_PRILLu</b>, <b>SDL_PRILLx</b>, or <b>SDL_PRILLX</b> instead.</p>
<p>Use it like this:</p>

<dl> 
 
<dd> <pre>SDL_Log(&quot;There are %&quot; SDL_PRILL_PREFIX &quot;d bottles of beer on the wall.&quot;, bottles);
    </pre> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
