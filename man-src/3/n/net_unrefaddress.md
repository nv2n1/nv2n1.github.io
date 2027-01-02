---
title: "NET_UnrefAddress(3)"
name: "net_unrefaddress"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_unrefaddress/"
description: "NET_UnrefAddress – Drop a reference to an NET_Address."
---

<p>NET_UnrefAddress – Drop a reference to an <b>NET_Address</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
void NET_UnrefAddress(NET_Address *address);</code></pre><h2>DESCRIPTION</h2>
<p>Since several pieces of the library might share a single <b>NET_Address</b>, including a background thread that's working on resolving, these objects are referenced counted. This allows everything that's using it to declare they still want it, and drop their reference to the address when they are done with it. The object's resources are freed when the last reference is dropped.</p>
<p>This function drops a reference to an <b>NET_Address</b>, decreasing its reference count by one.</p>
<p>The documentation will tell you when the app has to explicitly unref an address. For example, <b>NET_ResolveHostname</b>() creates addresses that are already referenced, so the caller needs to unref it when done.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>address</i></dt> 
<dd>The <b>NET_Address</b> to drop a reference to.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
