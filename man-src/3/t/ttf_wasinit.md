---
title: "TTF_WasInit(3)"
name: "ttf_wasinit"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttf_wasinit/"
description: "TTF_WasInit – Check if SDL_ttf is initialized."
---

<p>TTF_WasInit – Check if SDL_ttf is initialized.</p> <h2>HEADER FILE</h2>
<p>Defined in SDL3_ttf/SDL_ttf.h</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include "SDL3_ttf/SDL_ttf.h"
int TTF_WasInit(void);</code></pre><h2>DESCRIPTION</h2>
<p>This reports the number of times the library has been initialized by a call to <b>TTF_Init</b> (), without a paired deinitialization request from</p>
<p><b>TTF_Quit</b> ().</p>
<p>In short: if it's greater than zero, the library is currently initialized and ready to work. If zero, it is not initialized.</p>
<p>Despite the return value being a signed integer, this function should not return a negative number.</p>
 <h2>RETURN VALUE</h2>
<p>Returns the current number of initialization calls, that need to eventually be paired with this many calls to <b>TTF_Quit</b> ().</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_ttf 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>•</b>(3), <b>TTF_Init</b>(3), <b>•</b>(3), <b>TTF_Quit</b>(3)</p>
