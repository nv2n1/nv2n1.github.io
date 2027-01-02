---
title: "NET_GetAddressStatus(3)"
name: "net_getaddressstatus"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_getaddressstatus/"
description: "NET_GetAddressStatus – Check if an address is resolved, without blocking."
---

<p>NET_GetAddressStatus – Check if an address is resolved, without blocking.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
NET_Status NET_GetAddressStatus(NET_Address *address);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>NET_Address</b> objects returned by <b>NET_ResolveHostname</b> take time to do their work, so it does so _asynchronously_ instead of making your program wait an indefinite amount of time.</p>
<p>This function allows you to check the progress of that work without blocking.</p>
<p>Resolution can fail after some time (DNS server took awhile to reply that the hostname isn't recognized, etc), so be sure to check the result of this function instead of assuming it worked because it's non-zero!</p>
<p>Once an address is successfully resolved, it can be used to connect to the host represented by the address.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>address</i></dt> 
<dd>The <b>NET_Address</b> to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>NET_SUCCESS</b> if successfully resolved, <b>NET_FAILURE</b> if resolution failed, <b>NET_WAITING</b> if still resolving (this function timed out without resolution); if <b>NET_FAILURE</b>, call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_WaitUntilResolved</b>(3)</p>
