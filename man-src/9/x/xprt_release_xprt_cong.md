---
title: "xprt_release_xprt_cong(9)"
name: "xprt_release_xprt_cong"
section: "9"
letter: "x"
url: "/docs/linux/man/9-xprt_release_xprt_cong/"
description: "xprt_release_xprt_cong - allow other requests to use a transport"
---

xprt_release_xprt_cong - allow other requests to use a transport

<h2>Synopsis</h2>

<pre><code>void xprt_release_xprt_cong(struct rpc_xprt *xprt, struct rpc_task *task);</code></pre>

<h2>Arguments</h2>

<i>xprt</i>
<dl><dd>transport with other tasks potentially waiting</dd></dl>
 

 <i>task</i>
<dl><dd>task that is releasing access to the transport</dd></dl>

<h2>Description</h2>

Note that "task" can be NULL. Another task is awoken to use the transport if the transport's congestion window allows it.

<h2>Copyright</h2>


