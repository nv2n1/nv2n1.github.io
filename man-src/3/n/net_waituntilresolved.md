---
title: "NET_WaitUntilResolved(3)"
name: "net_waituntilresolved"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_waituntilresolved/"
description: "NET_WaitUntilResolved – Block until an address is resolved."
---

<p>NET_WaitUntilResolved – Block until an address is resolved.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
NET_Status NET_WaitUntilResolved(NET_Address *address, Sint32 timeout);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>NET_Address</b> objects returned by <b>NET_ResolveHostname</b> take time to do their work, so it does so _asynchronously_ instead of making your program wait an indefinite amount of time.</p>
<p>However, if you want your program to sleep until the address resolution is complete, you can call this function.</p>
<p>This function takes a timeout value, represented in milliseconds, of how long to wait for resolution to complete. Specifying a timeout of -1 instructs the library to wait indefinitely, and a timeout of 0 just checks the current status and returns immediately (and is functionally equivalent to calling <b>NET_GetAddressStatus</b>).</p>
<p>Resolution can fail after some time (DNS server took awhile to reply that the hostname isn't recognized, etc), so be sure to check the result of this function instead of assuming it worked!</p>
<p>Once an address is successfully resolved, it can be used to connect to the host represented by the address.</p>
<p>If you don't want your program to block, you can call <b>NET_GetAddressStatus</b> from time to time until you get a non-zero result.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>address</i></dt> 
<dd>The <b>NET_Address</b> object to wait on.</dd> 
<dt><i>timeout</i></dt> 
<dd>Number of milliseconds to wait for resolution to complete. -1 to wait indefinitely, 0 to check once without waiting.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>NET_SUCCESS</b> if successfully resolved, <b>NET_FAILURE</b> if resolution failed, <b>NET_WAITING</b> if still resolving (this function timed out without resolution); if <b>NET_FAILURE</b>, call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread, and several threads can block on the same address simultaneously.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_GetAddressStatus</b>(3)</p>
