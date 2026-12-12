---

title: "docker-network-disconnect(1)"
name: "docker-network-disconnect"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-network-disconnect/"
description: "docker-network-disconnect – Disconnect a container from a network"
---

<p> docker-network-disconnect &#8211; Disconnect a container from a network </p>
<h2>SYNOPSIS</h2>
<p> <code>docker network disconnect [OPTIONS] NETWORK CONTAINER</code> </p>
<h2>DESCRIPTION</h2>
<p> Disconnects a container from a network. </p>
<dl>
<dd>
<pre>
$ docker network disconnect multi-host-network container1
</pre>
</dd></dl>
<h2>OPTIONS</h2>
<p> <code>-f</code>, <code>--force</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Force the container to disconnect from a network</p>
<p> <code>-h</code>, <code>--help</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>help for disconnect</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-docker-network/">docker-network</a>(1)</code> </p>
