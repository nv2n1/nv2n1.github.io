---
title: "probe::sunrpc.clnt.shutdown_client(3)"
name: "probe-sunrpc-clnt-shutdown_client"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-sunrpc-clnt-shutdown_client/"
description: "probe::sunrpc.clnt.shutdown_client – Shutdown an RPC client"
---

<p>probe::sunrpc.clnt.shutdown_client – Shutdown an RPC client</p> <h2>SYNOPSIS</h2>
<pre><code>sunrpc.clnt.shutdown_client </code></pre><h2>VALUES</h2>
<p><i>om_ntrans</i></p>
<p>the count of RPC transmissions</p>
<p><i>om_ops</i></p>
<p>the count of operations</p>
<p><i>prot</i></p>
<p>the IP protocol number</p>
<p><i>om_rtt</i></p>
<p>the RPC RTT jiffies</p>
<p><i>clones</i></p>
<p>the number of clones</p>
<p><i>netreconn</i></p>
<p>the count of reconnections</p>
<p><i>om_execute</i></p>
<p>the RPC execution jiffies</p>
<p><i>progname</i></p>
<p>the RPC program name</p>
<p><i>tasks</i></p>
<p>the number of references</p>
<p><i>om_bytes_sent</i></p>
<p>the count of bytes out</p>
<p><i>port</i></p>
<p>the port number</p>
<p><i>om_bytes_recv</i></p>
<p>the count of bytes in</p>
<p><i>rpccnt</i></p>
<p>the count of RPC calls</p>
<p><i>vers</i></p>
<p>the RPC program version number</p>
<p><i>authflavor</i></p>
<p>the authentication flavor</p>
<p><i>prog</i></p>
<p>the RPC program number</p>
<p><i>om_queue</i></p>
<p>the jiffies queued for xmit</p>
<p><i>servername</i></p>
<p>the server machine name</p> <h2>SEE ALSO0</h2>
<p><i>tapset::rpc</i>(3stap)</p>
