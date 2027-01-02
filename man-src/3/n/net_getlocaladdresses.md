---
title: "NET_GetLocalAddresses(3)"
name: "net_getlocaladdresses"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_getlocaladdresses/"
description: "NET_GetLocalAddresses – Obtain a list of local addresses on the system."
---

<p>NET_GetLocalAddresses – Obtain a list of local addresses on the system.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
extern SDL_DECLSPEC NET_Address **SDLCALL NET_GetLocalAddresses(int *num_addresses);</code></pre><h2>DESCRIPTION</h2>
<p>This returns addresses that you can theoretically bind a socket to, to accept connections from other machines at that address.</p>
<p>You almost never need this function; first, it's hard to tell _what_ is a good address to bind to, without asking the user (who will likely find it equally hard to decide). Second, most machines will have lots of _private_ addresses that are accessible on the same LAN, but not public ones that are accessible from the outside Internet.</p>
<p>Usually it's better to use <b>NET_CreateServer</b>() or <b>NET_CreateDatagramSocket</b>() with a NULL address, to say &quot;bind to all interfaces.&quot;</p>
<p>The array of addresses returned from this is guaranteed to be NULL-terminated. You can also pass a pointer to an int, which will return the final count, not counting the NULL at the end of the array.</p>
<p>Pass the returned array to <b>NET_FreeLocalAddresses</b> when you are done with it. It is safe to keep any addresses you want from this array even after calling that function, as long as you called <b>NET_RefAddress</b>() on them.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>num_addresses</i></dt> 
<dd>on exit, will be set to the number of addresses returned. Can be NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns A NULL-terminated array of <b>NET_Address</b> pointers, one for each bindable address on the system, or NULL on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
