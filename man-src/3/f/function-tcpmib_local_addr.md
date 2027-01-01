---
title: "function::tcpmib_local_addr(3)"
name: "function-tcpmib_local_addr"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-tcpmib_local_addr/"
description: "function::tcpmib_local_addr – Get the source address"
---

<p>function::tcpmib_local_addr – Get the source address</p> <h2>SYNOPSIS</h2>
<pre><code>    tcpmib_local_addr:long(sk:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>sk</i></p>
<p>pointer to a struct inet_sock</p> <h2>DESCRIPTION</h2>
<p>Returns the saddr from a struct inet_sock in host order.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tcpmib</i>(3stap)</p>
