---
title: "probe::sunrpc.clnt.call_async(3)"
name: "probe-sunrpc-clnt-call_async"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-sunrpc-clnt-call_async/"
description: "probe::sunrpc.clnt.call_async – Make an asynchronous RPC call"
---

<p>probe::sunrpc.clnt.call_async – Make an asynchronous RPC call</p> <h2>SYNOPSIS</h2>
<pre><code>sunrpc.clnt.call_async </code></pre><h2>VALUES</h2>
<p><i>prot</i></p>
<p>the IP protocol number</p>
<p><i>proc</i></p>
<p>the procedure number in this RPC call</p>
<p><i>dead</i></p>
<p>whether this client is abandoned</p>
<p><i>progname</i></p>
<p>the RPC program name</p>
<p><i>flags</i></p>
<p>flags</p>
<p><i>xid</i></p>
<p>current transmission id</p>
<p><i>port</i></p>
<p>the port number</p>
<p><i>procname</i></p>
<p>the procedure name in this RPC call</p>
<p><i>vers</i></p>
<p>the RPC program version number</p>
<p><i>prog</i></p>
<p>the RPC program number</p>
<p><i>servername</i></p>
<p>the server machine name</p> <h2>SEE ALSO0</h2>
<p><i>tapset::rpc</i>(3stap)</p>
