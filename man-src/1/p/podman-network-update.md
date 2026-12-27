---
title: "podman-network-update(1)"
name: "podman-network-update"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-network-update/"
description: "podman-network-update – Update an existing Podman network"
---

<p>podman-network-update – Update an existing Podman network</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman network update [options] network</code></pre><h2>DESCRIPTION</h2>
<p>Allow changes to existing container networks. At present, only changes to the DNS servers in use by a network is supported.</p>

<p>NOTE: Only supported with the netavark network backend.</p>
 <h2>OPTIONS</h2> <h3><b>--dns-add</b></h3>
<p>Accepts array of DNS resolvers and add it to the existing list of resolvers configured for a network.</p>
 <h3><b>--dns-drop</b></h3>
<p>Accepts array of DNS resolvers and removes them from the existing list of resolvers configured for a network.</p>
 <h2>EXAMPLE</h2>
<p>Update a network:</p>

<pre>$ podman network update network1 --dns-add 8.8.8.8,1.1.1.1
</pre>

<p>Update a network and add/remove dns servers:</p>

<pre>$ podman network update network1 --dns-drop 8.8.8.8 --dns-add 3.3.3.3
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-network(1)</b>, <b>podman-network-inspect(1)</b>, <b>podman-network-ls(1)</b></p>
