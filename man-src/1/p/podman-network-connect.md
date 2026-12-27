---
title: "podman-network-connect(1)"
name: "podman-network-connect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-network-connect/"
description: "podman-network-connect – Connect a container to a network"
---

<p>podman-network-connect – Connect a container to a network</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman network connect [options] network container</code></pre><h2>DESCRIPTION</h2>
<p>Connects a container to a network. A container can be connected to a network by name or by ID. Once connected, the container can communicate with other containers in the same network.</p>
 <h2>OPTIONS</h2> <h3><b>--alias</b>=<i>name</i></h3>
<p>Add network-scoped alias for the container. If the network has DNS enabled (<b>podman network inspect -f {{.DNSEnabled}} &lt;NAME&gt;</b>), these aliases can be used for name resolution on the given network. Multiple <i>--alias</i> options may be specified as input. NOTE: When using CNI, a container only has access to aliases on the first network that it joins. This limitation does not exist with netavark/aardvark-dns.</p>
 <h3><b>--ip</b>=<i>address</i></h3>
<p>Set a static ipv4 address for this container on this network.</p>
 <h3><b>--ip6</b>=<i>address</i></h3>
<p>Set a static ipv6 address for this container on this network.</p>
 <h3><b>--mac-address</b>=<i>address</i></h3>
<p>Set a static mac address for this container on this network.</p>
 <h2>EXAMPLES</h2>
<p>Connect specified container to a named network:</p>

<pre>podman network connect test web
</pre>

<p>Connect specified container to named network with two aliases:</p>

<pre>podman network connect --alias web1 --alias web2 test web
</pre>

<p>Connect specified container to named network with a static ip:</p>

<pre>podman network connect --ip 10.89.1.13 test web
</pre>

<p>Connect specified container to named network with a static mac address:</p>

<pre>podman network connect --mac-address 92:d0:c6:0a:29:33 test web
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-network(1)</b>, <b>podman-network-inspect(1)</b>, <b>podman-network-disconnect(1)</b></p>
 <h2>HISTORY</h2>
<p>November 2020, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>
