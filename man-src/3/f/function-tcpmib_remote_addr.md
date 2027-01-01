---
title: "function::tcpmib_remote_addr(3)"
name: "function-tcpmib_remote_addr"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-tcpmib_remote_addr/"
description: "function::tcpmib_remote_addr – Get the remote address"
---

<p>function::tcpmib_remote_addr – Get the remote address</p> <h2>SYNOPSIS</h2>
<pre><code>    tcpmib_remote_addr:long(sk:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>sk</i></p>
<p>pointer to a struct inet_sock</p> <h2>DESCRIPTION</h2>
<p>Returns the daddr from a struct inet_sock in host order.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tcpmib</i>(3stap)</p>
