---
title: "NET_CompareAddresses(3)"
name: "net_compareaddresses"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_compareaddresses/"
description: "NET_CompareAddresses – Compare two NET_Address objects."
---

<p>NET_CompareAddresses – Compare two <b>NET_Address</b> objects.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
int NET_CompareAddresses(const NET_Address *a, const NET_Address *b);</code></pre><h2>DESCRIPTION</h2>
<p>This compares two addresses, returning a value that is useful for qsort (or SDL_qsort).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>a</i></dt> 
<dd>first address to compare.</dd> 
<dt><i>b</i></dt> 
<dd>second address to compare.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a value less than zero if <b>a</b> is &quot;less than&quot; <b>b</b>, a value greater than zero if &quot;greater than&quot;, zero if equal.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
