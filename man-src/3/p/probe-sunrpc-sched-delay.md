---
title: "probe::sunrpc.sched.delay(3)"
name: "probe-sunrpc-sched-delay"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-sunrpc-sched-delay/"
description: "probe::sunrpc.sched.delay – Delay an RPC task"
---

<p>probe::sunrpc.sched.delay – Delay an RPC task</p> <h2>SYNOPSIS</h2>
<pre><code>sunrpc.sched.delay </code></pre><h2>VALUES</h2>
<p><i>xid</i></p>
<p>the transmission id in the RPC call</p>
<p><i>delay</i></p>
<p>the time delayed</p>
<p><i>vers</i></p>
<p>the program version in the RPC call</p>
<p><i>prog</i></p>
<p>the program number in the RPC call</p>
<p><i>prot</i></p>
<p>the IP protocol in the RPC call</p>
<p><i>tk_flags</i></p>
<p>the flags of the task</p>
<p><i>tk_pid</i></p>
<p>the debugging id of the task</p> <h2>SEE ALSO0</h2>
<p><i>tapset::rpc</i>(3stap)</p>
