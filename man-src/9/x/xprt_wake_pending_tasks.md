---
title: "xprt_wake_pending_tasks(9)"
name: "xprt_wake_pending_tasks"
section: "9"
letter: "x"
url: "/docs/linux/man/9-xprt_wake_pending_tasks/"
description: "xprt_wake_pending_tasks - wake all tasks on a transport's pending queue"
---

xprt_wake_pending_tasks - wake all tasks on a transport's pending queue

<h2>Synopsis</h2>

<pre><code>void xprt_wake_pending_tasks(struct rpc_xprt *xprt, int status);</code></pre>

<h2>Arguments</h2>

<i>xprt</i>
<dl><dd>transport with waiting tasks</dd></dl>
 

 <i>status</i>
<dl><dd>result code to plant in each task before waking it</dd></dl>

<h2>Copyright</h2>


