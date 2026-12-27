---
title: "podman-network-disconnect(1)"
name: "podman-network-disconnect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-network-disconnect/"
description: "podman-network-disconnect – Disconnect a container from a network"
---

<p>podman-network-disconnect – Disconnect a container from a network</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman network disconnect [options] network container</code></pre><h2>DESCRIPTION</h2>
<p>Disconnects a container from a network. A container can be disconnected from a network by name or by ID. If all networks are disconnected from the container, it behaves like a container created with <b>--network=none</b> and it does not have network connectivity until a network is connected again.</p>
 <h2>OPTIONS</h2> <h3><b>--force</b>, <b>-f</b></h3>
<p>Force the container to disconnect from a network</p>
 <h2>EXAMPLE</h2>
<p>Disconnect container from specified network:</p>

<pre>podman network disconnect test web
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-network(1)</b>, <b>podman-network-connect(1)</b></p>
 <h2>HISTORY</h2>
<p>November 2020, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>
