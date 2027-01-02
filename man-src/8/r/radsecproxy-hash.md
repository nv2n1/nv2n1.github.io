---
title: "radsecproxy-hash(8)"
name: "radsecproxy-hash"
section: "8"
letter: "r"
url: "/docs/linux/man/8-radsecproxy-hash/"
description: "radsecproxy-hash – print digests of Ethernet MAC addresses"
---

<p>radsecproxy-hash – print digests of Ethernet MAC addresses</p>
 <h2>SYNOPSIS</h2>
<pre><code>radsecproxy-hash [-h] [-k KEY] [MAC...]</code></pre><h2>DESCRIPTION</h2>
<p>Print the hash or hmac of Ethernet <i>MAC</i> addresses</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help and exit  </dd> 
<dt><b>-k <i>KEY</i></b></dt> 
<dd>perform HMAC calculation using key <i>KEY</i>  </dd> 
<dt>With no <i>MAC</i>, read from standard input</dt> 

</dl> <h2>SEE ALSO</h2>
<p>radsecproxy.conf(5)</p>
