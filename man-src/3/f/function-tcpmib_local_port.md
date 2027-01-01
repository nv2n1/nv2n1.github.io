---
title: "function::tcpmib_local_port(3)"
name: "function-tcpmib_local_port"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-tcpmib_local_port/"
description: "function::tcpmib_local_port – Get the local port"
---

<p>function::tcpmib_local_port – Get the local port</p> <h2>SYNOPSIS</h2>
<pre><code>    tcpmib_local_port:long(sk:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>sk</i></p>
<p>pointer to a struct inet_sock</p> <h2>DESCRIPTION</h2>
<p>Returns the sport from a struct inet_sock in host order.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tcpmib</i>(3stap)</p>
