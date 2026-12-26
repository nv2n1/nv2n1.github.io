---

title: "docker-network-connect(1)"
name: "docker-network-connect"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-network-connect/"
description: "docker-network-connect – Connect a container to a network"
---

<p>docker-network-connect – Connect a container to a network</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker network connect [OPTIONS] NETWORK CONTAINER</code></pre><h2>DESCRIPTION</h2>
<p>Connects a container to a network. You can connect a container by name or by ID. Once connected, the container can communicate with other containers in the same network.</p>

<pre>$ docker network connect multi-host-network container1
</pre>

<p>You can also use the <b>docker run --network=&lt;network-name&gt;</b> option to start a container and immediately connect it to a network.</p>

<pre>$ docker run -itd --network=multi-host-network --ip 172.20.88.22 --ip6 2001:db8::8822 busybox
</pre>

<p>You can pause, restart, and stop containers that are connected to a network. A container connects to its configured networks when it runs.</p>

<p>If specified, the container's IP address(es) is reapplied when a stopped container is restarted. If the IP address is no longer available, the container fails to start. One way to guarantee that the IP address is available is to specify an <b>--ip-range</b> when creating the network, and choose the static IP address(es) from outside that range. This ensures that the IP address is not given to another container while this container is not on the network.</p>

<pre>$ docker network create --subnet 172.20.0.0/16 --ip-range 172.20.240.0/20 multi-host-network
$ docker network connect --ip 172.20.128.2 multi-host-network container2
</pre>

<p>To verify the container is connected, use the <b>docker network inspect</b> command. Use <b>docker network disconnect</b> to remove a container from the network.</p>

<p>Once connected in network, containers can communicate using only another container's IP address or name. For <b>overlay</b> networks or custom plugins that support multi-host connectivity, containers connected to the same multi-host network but launched from different Engines can also communicate in this way.</p>

<p>You can connect a container to one or more networks. The networks need not be the same type. For example, you can connect a single container bridge and overlay networks.</p>

 <h2>OPTIONS</h2>
<p><b>--alias</b>=[] 	Add network-scoped alias for the container</p>

<p><b>--driver-opt</b>=[] 	driver options for the network</p>

<p><b>--gw-priority</b>=0 	Highest gw-priority provides the default gateway. Accepts positive and negative values.</p>

<p><b>--ip</b>= 	IPv4 address (e.g., &quot;172.30.100.104&quot;)</p>

<p><b>--ip6</b>= 	IPv6 address (e.g., &quot;2001:db8::33&quot;)</p>

<p><b>--link</b>= 	Add link to another container</p>

<p><b>--link-local-ip</b>=[] 	Add a link-local address for the container</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-network/">docker-network</a>(1)</b></p>
