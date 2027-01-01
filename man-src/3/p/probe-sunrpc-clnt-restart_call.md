---
title: "probe::sunrpc.clnt.restart_call(3)"
name: "probe-sunrpc-clnt-restart_call"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-sunrpc-clnt-restart_call/"
description: "probe::sunrpc.clnt.restart_call – Restart an asynchronous RPC call"
---

<p>probe::sunrpc.clnt.restart_call – Restart an asynchronous RPC call</p> <h2>SYNOPSIS</h2>
<pre><code>sunrpc.clnt.restart_call </code></pre><h2>VALUES</h2>
<p><i>tk_priority</i></p>
<p>the task priority</p>
<p><i>tk_pid</i></p>
<p>the debugging aid of task</p>
<p><i>tk_runstate</i></p>
<p>the task run status</p>
<p><i>tk_flags</i></p>
<p>the task flags</p>
<p><i>servername</i></p>
<p>the server machine name</p>
<p><i>prog</i></p>
<p>the RPC program number</p>
<p><i>xid</i></p>
<p>the transmission id</p> <h2>SEE ALSO0</h2>
<p><i>tapset::rpc</i>(3stap)</p>
