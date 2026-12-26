---

title: "docker-network-disconnect(1)"
name: "docker-network-disconnect"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-network-disconnect/"
description: "docker-network-disconnect – Disconnect a container from a network"
---

<p>docker-network-disconnect – Disconnect a container from a network</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker network disconnect [OPTIONS] NETWORK CONTAINER</code></pre><h2>DESCRIPTION</h2>
<p>Disconnects a container from a network.</p>

<pre>$ docker network disconnect multi-host-network container1
</pre>

 <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--force</b>[=false] 	Force the container to disconnect from a network</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-network/">docker-network</a>(1)</b></p>
