---
title: "function::ipmib_tcp_local_port(3)"
name: "function-ipmib_tcp_local_port"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-ipmib_tcp_local_port/"
description: "function::ipmib_tcp_local_port – Get the local tcp port"
---

<p>function::ipmib_tcp_local_port – Get the local tcp port</p> <h2>SYNOPSIS</h2>
<pre><code>    ipmib_tcp_local_port:long(skb:long,SourceIsLocal:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>skb</i></p>
<p>pointer to a struct sk_buff</p>
<p><i>SourceIsLocal</i></p>
<p>flag to indicate whether local operation</p> <h2>DESCRIPTION</h2>
<p>Returns the local tcp port from <i>skb</i>.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ipmib</i>(3stap)</p>
