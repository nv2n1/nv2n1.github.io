---
title: "function::ipmib_remote_addr(3)"
name: "function-ipmib_remote_addr"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-ipmib_remote_addr/"
description: "function::ipmib_remote_addr – Get the remote ip address"
---

<p>function::ipmib_remote_addr – Get the remote ip address</p> <h2>SYNOPSIS</h2>
<pre><code>    ipmib_remote_addr:long(skb:long,SourceIsLocal:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>skb</i></p>
<p>pointer to a struct sk_buff</p>
<p><i>SourceIsLocal</i></p>
<p>flag to indicate whether local operation</p> <h2>DESCRIPTION</h2>
<p>Returns the remote ip address from <i>skb</i>.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ipmib</i>(3stap)</p>
