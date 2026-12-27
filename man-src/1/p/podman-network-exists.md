---
title: "podman-network-exists(1)"
name: "podman-network-exists"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-network-exists/"
description: "podman-network-exists – Check if the given network exists"
---

<p>podman-network-exists – Check if the given network exists</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman network exists network</code></pre><h2>DESCRIPTION</h2>
<p><b>podman network exists</b> checks if a network exists. The <b>Name</b> or <b>ID</b> of the network may be used as input. Podman returns an exit code of <b>0</b> when the network is found. A <b>1</b> is returned otherwise. An exit code of <b>125</b> indicates there was another issue.</p>
 <h2>OPTIONS</h2> <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h2>EXAMPLE</h2>
<p>Check if specified network exists (the network does actually exist):</p>

<pre>$ podman network exists net1
$ echo $?
0
</pre>

<p>Check if nonexistent network exists:</p>

<pre>$ podman network exists webbackend
$ echo $?
1
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-network(1)</b></p>
 <h2>HISTORY</h2>
<p>January 2021, Originally compiled by Paul Holzinger <b>&lt;paul.holzinger@web.de&gt;</b></p>
