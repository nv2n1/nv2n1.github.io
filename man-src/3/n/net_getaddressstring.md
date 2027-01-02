---
title: "NET_GetAddressString(3)"
name: "net_getaddressstring"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_getaddressstring/"
description: "NET_GetAddressString – Get a human-readable string from a resolved address."
---

<p>NET_GetAddressString – Get a human-readable string from a resolved address.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
const char * NET_GetAddressString(NET_Address *address);</code></pre><h2>DESCRIPTION</h2>
<p>This returns a string that's &quot;human-readable&quot;, in that it's probably a string of numbers and symbols, like &quot;159.203.69.7&quot; or &quot;2604:a880:800:a1::71f:3001&quot;. It won't be the original hostname (like &quot;icculus.org&quot;), but it's suitable for writing to a log file, etc.</p>
<p>Do not free or modify the returned string; it belongs to the <b>NET_Address</b> that was queried, and is valid as long as the object lives. Either make sure the address has a reference as long as you need this or make a copy of the string.</p>
<p>This will return NULL if resolution is still in progress, or if resolution failed. You can use <b>NET_GetAddressStatus</b>() or <b>NET_WaitUntilResolved</b>() to make sure resolution has successfully completed before calling this.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>address</i></dt> 
<dd>The <b>NET_Address</b> to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a string, or NULL on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_GetAddressStatus</b>(3), <b>NET_WaitUntilResolved</b>(3)</p>
