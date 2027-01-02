---
title: "NET_GetAddressBytes(3)"
name: "net_getaddressbytes"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_getaddressbytes/"
description: "NET_GetAddressBytes – Get the protocol-level bytes of a network address from a resolved address."
---

<p>NET_GetAddressBytes – Get the protocol-level bytes of a network address from a resolved address.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
const void * NET_GetAddressBytes(NET_Address *address, int *num_bytes);</code></pre><h2>DESCRIPTION</h2>
<p>This data is not human-readable, is protocol-specific, and might not even be in a specific byte order.</p>
<p>This is only useful for possibly hashing, to map a address to a specific player in a game, or possibly for handing to a system-level networking API (which is _not_ recommended; an app does this at their own risk).</p>
<p>Do not store these bytes for future runs of the program; there is no promise the format won't change.</p>
<p>On return <b>*num_bytes</b> will hold the number of bytes provided with the address. Since the data is not NULL-terminated, this is the only way to determine its size; as such, this parameter must not be NULL.</p>
<p>Do not free or modify the returned data; it belongs to the <b>NET_Address</b> that was queried, and is valid as long as the object lives. Either make sure the address has a reference as long as you need this or make a copy of the bytes.</p>
<p>This will return NULL if resolution is still in progress, or if resolution failed. You can use <b>NET_GetAddressStatus</b>() or <b>NET_WaitUntilResolved</b>() to make sure resolution has successfully completed before calling this.</p>
<p>A human-readable version is available in <b>NET_GetAddressString</b>() and isn't any less efficient to query than the raw bytes.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>address</i></dt> 
<dd>The <b>NET_Address</b> to query.</dd> 
<dt><i>num_bytes</i></dt> 
<dd>on return, will be set to the number of bytes returned.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to bytes, or NULL on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_GetAddressString</b>(3), <b>NET_GetAddressStatus</b>(3), <b>NET_WaitUntilResolved</b>(3)</p>
