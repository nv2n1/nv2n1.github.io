---
title: "NET_ResolveHostname(3)"
name: "net_resolvehostname"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_resolvehostname/"
description: "NET_ResolveHostname – Resolve a human-readable hostname."
---

<p>NET_ResolveHostname – Resolve a human-readable hostname.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
NET_Address * NET_ResolveHostname(const char *host);</code></pre><h2>DESCRIPTION</h2>
<p>SDL_net doesn't operate on human-readable hostnames (like <b>www.libsdl.org</b> but on computer-readable addresses. This function converts from one to the other. This process is known as &quot;resolving&quot; an address.</p>
<p>You can also use this to turn IP address strings (like &quot;159.203.69.7&quot;) into <b>NET_Address</b> objects.</p>
<p>Note that resolving an address is an asynchronous operation, since the library will need to ask a server on the internet to get the information it needs, and this can take time (and possibly fail later). This function will not block. It either returns NULL (catastrophic failure) or an unresolved <b>NET_Address</b>. Until the address resolves, it can't be used.</p>
<p>If you want to block until the resolution is finished, you can call <b>NET_WaitUntilResolved</b>(). Otherwise, you can do a non-blocking check with <b>NET_GetAddressStatus</b>().</p>
<p>When you are done with the returned <b>NET_Address</b>, call <b>NET_UnrefAddress</b>() to dispose of it. You need to do this even if resolution later fails asynchronously.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>host</i></dt> 
<dd>The hostname to resolve.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns A new <b>NET_Address</b> on success, NULL on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_WaitUntilResolved</b>(3), <b>NET_GetAddressStatus</b>(3), <b>NET_RefAddress</b>(3), <b>NET_UnrefAddress</b>(3)</p>
