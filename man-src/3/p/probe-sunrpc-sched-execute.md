---
title: "probe::sunrpc.sched.execute(3)"
name: "probe-sunrpc-sched-execute"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-sunrpc-sched-execute/"
description: "probe::sunrpc.sched.execute – Execute the RPC `scheduler'"
---

<p>probe::sunrpc.sched.execute – Execute the RPC `scheduler'</p> <h2>SYNOPSIS</h2>
<pre><code>sunrpc.sched.execute </code></pre><h2>VALUES</h2>
<p><i>tk_flags</i></p>
<p>the flags of the task</p>
<p><i>prot</i></p>
<p>the IP protocol in the RPC call</p>
<p><i>tk_pid</i></p>
<p>the debugging id of the task</p>
<p><i>vers</i></p>
<p>the program version in the RPC call</p>
<p><i>xid</i></p>
<p>the transmission id in the RPC call</p>
<p><i>prog</i></p>
<p>the program number in the RPC call</p> <h2>SEE ALSO0</h2>
<p><i>tapset::rpc</i>(3stap)</p>
