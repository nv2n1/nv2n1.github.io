---
title: "probe::sunrpc.svc.destroy(3)"
name: "probe-sunrpc-svc-destroy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-sunrpc-svc-destroy/"
description: "probe::sunrpc.svc.destroy – Destroy an RPC service"
---

<p>probe::sunrpc.svc.destroy – Destroy an RPC service</p> <h2>SYNOPSIS</h2>
<pre><code>sunrpc.svc.destroy </code></pre><h2>VALUES</h2>
<p><i>sv_nrthreads</i></p>
<p>the number of concurrent threads</p>
<p><i>sv_progname</i></p>
<p>the name of the program</p>
<p><i>rpccnt</i></p>
<p>the count of valid RPC requests</p>
<p><i>netcnt</i></p>
<p>the count of received RPC requests</p>
<p><i>rpcbadauth</i></p>
<p>the count of requests drooped for authentication failure</p>
<p><i>nettcpconn</i></p>
<p>the count of accepted TCP connections</p>
<p><i>rpcbadfmt</i></p>
<p>the count of requests dropped for bad formats</p>
<p><i>sv_prog</i></p>
<p>the number of the program</p>
<p><i>sv_name</i></p>
<p>the service name</p> <h2>SEE ALSO0</h2>
<p><i>tapset::rpc</i>(3stap)</p>
