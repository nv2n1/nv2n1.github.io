---
title: "NET_Init(3)"
name: "net_init"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_init/"
description: "NET_Init – Initialize the SDL_net library."
---

<p>NET_Init – Initialize the SDL_net library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
bool NET_Init(void);</code></pre><h2>DESCRIPTION</h2>
<p>This must be successfully called once before (almost) any other SDL_net function can be used.</p>
<p>It is safe to call this multiple times; the library will only initialize once, and won't deinitialize until <b>NET_Quit</b>() has been called a matching number of times. Extra attempts to init report success.</p>
 <h2>RETURN VALUE</h2>
<p>Returns true on success, false on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_Quit</b>(3)</p>
