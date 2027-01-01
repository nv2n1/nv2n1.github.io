---
title: "probe::sunrpc.sched.release_task(3)"
name: "probe-sunrpc-sched-release_task"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-sunrpc-sched-release_task/"
description: "probe::sunrpc.sched.release_task – Release all resources associated with a task"
---

<p>probe::sunrpc.sched.release_task – Release all resources associated with a task</p> <h2>SYNOPSIS</h2>
<pre><code>sunrpc.sched.release_task </code></pre><h2>VALUES</h2>
<p><i>xid</i></p>
<p>the transmission id in the RPC call</p>
<p><i>vers</i></p>
<p>the program version in the RPC call</p>
<p><i>prog</i></p>
<p>the program number in the RPC call</p>
<p><i>prot</i></p>
<p>the IP protocol in the RPC call</p>
<p><i>tk_flags</i></p>
<p>the flags of the task</p> <h2>DESCRIPTION</h2>
<p><b>rpc_release_task</b> function might not be found for a particular kernel. So, if we can't find it, just return '-1' for everything.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::rpc</i>(3stap)</p>
