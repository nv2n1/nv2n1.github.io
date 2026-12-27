---
title: "podman-network-reload(1)"
name: "podman-network-reload"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-network-reload/"
description: "podman-network-reload – Reload network configuration for containers"
---

<p>podman-network-reload – Reload network configuration for containers</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman network reload [options] [container...]</code></pre><h2>DESCRIPTION</h2>
<p>Reload one or more container network configurations.</p>

<p>Rootful Podman relies on iptables rules in order to provide network connectivity. If the iptables rules are deleted, this happens for example with <b>firewall-cmd --reload</b>, the container loses network connectivity. This command restores the network connectivity.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Reload network configuration of all containers.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h2>EXAMPLE</h2>
<p>Reload the network configuration after a firewall reload:</p>

<pre># podman run -p 80:80 -d nginx
b1b538e8bc4078fc3ee1c95b666ebc7449b9a97bacd15bcbe464a29e1be59c1c
# curl 127.0.0.1
works
# sudo firewall-cmd --reload
success
# curl 127.0.0.1
hangs
# podman network reload b1b538e8bc40
b1b538e8bc4078fc3ee1c95b666ebc7449b9a97bacd15bcbe464a29e1be59c1c
# curl 127.0.0.1
works
</pre>

<p>Reload the network configuration for all containers:</p>

<pre># podman network reload --all
b1b538e8bc4078fc3ee1c95b666ebc7449b9a97bacd15bcbe464a29e1be59c1c
fe7e8eca56f844ec33af10f0aa3b31b44a172776e3277b9550a623ed5d96e72b
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-network(1)</b></p>
 <h2>HISTORY</h2>
<p>December 2020, Originally compiled by Paul Holzinger paul.holzinger@web.de ⟨mailto:paul.holzinger@web.de⟩</p>
