---
title: "SDL_HINT_MAIN_CALLBACK_RATE(3)"
name: "sdl_hint_main_callback_rate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_hint_main_callback_rate/"
description: "SDL_HINT_MAIN_CALLBACK_RATE – Request SDL_AppIterate() be called at a specific rate."
---

<p>SDL_HINT_MAIN_CALLBACK_RATE – Request <b>SDL_AppIterate</b>() be called at a specific rate.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_hints.h&gt;
#define SDL_HINT_MAIN_CALLBACK_RATE "SDL_MAIN_CALLBACK_RATE"</code></pre><h2>DESCRIPTION</h2>
<p>If this is set to a number, it represents Hz, so &quot;60&quot; means try to iterate 60 times per second. &quot;0&quot; means to iterate as fast as possible. Negative values are illegal, but reserved, in case they are useful in a future revision of SDL.</p>
<p>There are other strings that have special meaning. If set to &quot;waitevent&quot;, <b>SDL_AppIterate</b> will not be called until new event(s) have arrived (and been processed by <b>SDL_AppEvent</b>). This can be useful for apps that are completely idle except in response to input.</p>
<p>On some platforms, or if you are using <b>SDL_main</b> instead of <b>SDL_AppIterate</b>, this hint is ignored. When the hint can be used, it is allowed to be changed at any time.</p>
<p>This defaults to 0, and specifying NULL for the hint's value will restore the default.</p>
<p>This doesn't have to be an integer value. For example, &quot;59.94&quot; won't be rounded to an integer rate; the digits after the decimal are actually respected.</p>
<p>This hint can be set anytime.</p>
 <h2>AVAILABILITY</h2>
<p>This hint is available since SDL 3.2.0.</p>
