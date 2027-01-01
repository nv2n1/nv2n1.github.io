---
title: "probe::sunrpc.svc.process(3)"
name: "probe-sunrpc-svc-process"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-sunrpc-svc-process/"
description: "probe::sunrpc.svc.process – Process an RPC request"
---

<p>probe::sunrpc.svc.process – Process an RPC request</p> <h2>SYNOPSIS</h2>
<pre><code>sunrpc.svc.process </code></pre><h2>VALUES</h2>
<p><i>sv_name</i></p>
<p>the service name</p>
<p><i>sv_prog</i></p>
<p>the number of the program</p>
<p><i>rq_prot</i></p>
<p>the IP protocol of the reqeust</p>
<p><i>rq_proc</i></p>
<p>the procedure number in the request</p>
<p><i>rq_prog</i></p>
<p>the program number in the request</p>
<p><i>rq_xid</i></p>
<p>the transmission id in the request</p>
<p><i>peer_ip</i></p>
<p>the peer address where the request is from</p>
<p><i>rq_vers</i></p>
<p>the program version in the request</p>
<p><i>sv_nrthreads</i></p>
<p>the number of concurrent threads</p> <h2>SEE ALSO0</h2>
<p><i>tapset::rpc</i>(3stap)</p>
