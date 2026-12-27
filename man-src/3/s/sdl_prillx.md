---
title: "SDL_PRILLX(3)"
name: "sdl_prillx"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_prillx/"
description: "SDL_PRILLX – A printf-formatting string for an unsigned long long value as upper-case hexadecimal."
---

<p>SDL_PRILLX – A printf-formatting string for an <b>unsigned long long</b> value as upper-case hexadecimal.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_PRILLX SDL_PRILL_PREFIX "X"</code></pre><h2>DESCRIPTION</h2>
<p>Use it like this:</p>

<dl> 
 
<dd> <pre>SDL_Log(&quot;There are %&quot; SDL_PRILLX &quot; bottles of beer on the wall.&quot;, bottles);
    </pre> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
