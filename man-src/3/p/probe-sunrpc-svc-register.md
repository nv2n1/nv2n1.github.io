---
title: "probe::sunrpc.svc.register(3)"
name: "probe-sunrpc-svc-register"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-sunrpc-svc-register/"
description: "probe::sunrpc.svc.register – Register an RPC service with the local portmapper"
---

<p>probe::sunrpc.svc.register – Register an RPC service with the local portmapper</p> <h2>SYNOPSIS</h2>
<pre><code>sunrpc.svc.register </code></pre><h2>VALUES</h2>
<p><i>port</i></p>
<p>the port number</p>
<p><i>prog</i></p>
<p>the number of the program</p>
<p><i>prot</i></p>
<p>the IP protocol number</p>
<p><i>sv_name</i></p>
<p>the service name</p>
<p><i>progname</i></p>
<p>the name of the program</p> <h2>DESCRIPTION</h2>
<p>If <i>proto</i> and <i>port</i> are both 0, then unregister a service.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::rpc</i>(3stap)</p>
