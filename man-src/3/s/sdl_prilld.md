---
title: "SDL_PRILLd(3)"
name: "sdl_prilld"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_prilld/"
description: "SDL_PRILLd – A printf-formatting string for a long long value."
---

<p>SDL_PRILLd – A printf-formatting string for a <b>long long</b> value.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_stdinc.h&gt;
#define SDL_PRILLd SDL_PRILL_PREFIX "d"</code></pre><h2>DESCRIPTION</h2>
<p>Use it like this:</p>

<dl> 
 
<dd> <pre>SDL_Log(&quot;There are %&quot; SDL_PRILLd &quot; bottles of beer on the wall.&quot;, bottles);
    </pre> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This macro is available since SDL 3.2.0.</p>
