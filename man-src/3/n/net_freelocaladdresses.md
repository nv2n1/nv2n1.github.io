---
title: "NET_FreeLocalAddresses(3)"
name: "net_freelocaladdresses"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_freelocaladdresses/"
description: "NET_FreeLocalAddresses – Free the results from NET_GetLocalAddresses."
---

<p>NET_FreeLocalAddresses – Free the results from <b>NET_GetLocalAddresses</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
void NET_FreeLocalAddresses(NET_Address **addresses);</code></pre><h2>DESCRIPTION</h2>
<p>This will unref all addresses in the array and free the array itself.</p>
<p>Since addresses are reference counted, it is safe to keep any addresses you want from this array even after calling this function, as long as you called <b>NET_RefAddress</b>() on them first.</p>
<p>It is safe to pass a NULL in here, it will be ignored.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>addresses</i></dt> 
<dd>A pointer returned by <b>NET_GetLocalAddresses</b>().  </dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
