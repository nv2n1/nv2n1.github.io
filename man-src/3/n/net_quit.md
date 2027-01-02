---
title: "NET_Quit(3)"
name: "net_quit"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_quit/"
description: "NET_Quit – Deinitialize the SDL_net library."
---

<p>NET_Quit – Deinitialize the SDL_net library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
void NET_Quit(void);</code></pre><h2>DESCRIPTION</h2>
<p>This must be called when done with the library, probably at the end of your program.</p>
<p>It is safe to call this multiple times; the library will only deinitialize once, when this function is called the same number of times as <b>NET_Init</b> was successfully called.</p>
<p>Once you have successfully deinitialized the library, it is safe to call <b>NET_Init</b> to reinitialize it for further use.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_Init</b>(3)</p>
