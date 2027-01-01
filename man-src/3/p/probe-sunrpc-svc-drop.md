---
title: "probe::sunrpc.svc.drop(3)"
name: "probe-sunrpc-svc-drop"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-sunrpc-svc-drop/"
description: "probe::sunrpc.svc.drop – Drop RPC request"
---

<p>probe::sunrpc.svc.drop – Drop RPC request</p> <h2>SYNOPSIS</h2>
<pre><code>sunrpc.svc.drop </code></pre><h2>VALUES</h2>
<p><i>rq_prog</i></p>
<p>the program number in the request</p>
<p><i>rq_xid</i></p>
<p>the transmission id in the request</p>
<p><i>peer_ip</i></p>
<p>the peer address where the request is from</p>
<p><i>rq_vers</i></p>
<p>the program version in the request</p>
<p><i>sv_name</i></p>
<p>the service name</p>
<p><i>rq_prot</i></p>
<p>the IP protocol of the reqeust</p>
<p><i>rq_proc</i></p>
<p>the procedure number in the request</p> <h2>SEE ALSO0</h2>
<p><i>tapset::rpc</i>(3stap)</p>
