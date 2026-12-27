---
title: "podman-network(1)"
name: "podman-network"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-network/"
description: "podman-network – Manage Podman networks"
---

<p>podman-network – Manage Podman networks</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman network subcommand</code></pre><h2>DESCRIPTION</h2>
<p>The network command manages networks for Podman.</p>

<p>Podman supports two network backends Netavark and CNI. Netavark is the default network backend and was added in Podman version 4.0. CNI is deprecated and will be removed in the next major Podman version 5.0, in preference of Netavark. To configure the network backend use the <b>network_backend</b> key under the <b>[Network]</b> in <b>containers.conf(5)</b>. New systems use netavark by default, to check what backend is used run <b>podman info --format {{.Host.NetworkBackend}}</b>.</p>

<p>All network commands work for both backends but CNI and Netavark use different config files so networks have to be created again after a backend change.</p>
 <h2>COMMANDS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Command</b></td> <td><b>Man Page</b></td> <td><b>Description</b></td> </tr> <tr> <td>connect</td> <td>podman-network-connect(1)</td> <td>Connect a container to a network</td> </tr> <tr> <td>create</td> <td>podman-network-create(1)</td> <td>Create a Podman network</td> </tr> <tr> <td>disconnect</td> <td>podman-network-disconnect(1)</td> <td>Disconnect a container from a network</td> </tr> <tr> <td>exists</td> <td>podman-network-exists(1)</td> <td>Check if the given network exists</td> </tr> <tr> <td>inspect</td> <td>podman-network-inspect(1)</td> <td>Display the network configuration for one or more networks</td> </tr> <tr> <td>ls</td> <td>podman-network-ls(1)</td> <td>Display a summary of networks</td> </tr> <tr> <td>prune</td> <td>podman-network-prune(1)</td> <td>Remove all unused networks</td> </tr> <tr> <td>reload</td> <td>podman-network-reload(1)</td> <td>Reload network configuration for containers</td> </tr> <tr> <td>rm</td> <td>podman-network-rm(1)</td> <td>Remove one or more networks</td> </tr> <tr> <td>update</td> <td>podman-network-update(1)</td> <td>Update an existing Podman network</td> </tr>
</table>
 <h2>SUBNET NOTES</h2>
<p>Podman requires specific default IPs and, thus, network subnets. The default values used by Podman can be modified in the <b>containers.conf(5)</b> file.</p>
 <h3>Podman network</h3>
<p>The default bridge network (called <b>podman</b>) uses 10.88.0.0/16 as a subnet. When Podman runs as root, the <b>podman</b> network is used as default. It is the same as adding the option <b>--network bridge</b> or <b>--network podman</b>. This subnet can be changed in <b>containers.conf(5)</b> under the [network] section. Set the <b>default_subnet</b> to any subnet that is free in the environment. The name of the default network can also be changed from <b>podman</b> to another name using the default network key. Note that this is only done when no containers are running.</p>
 <h3>Pasta</h3>
<p>Pasta by default performs no Network Address Translation (NAT) and copies the IPs from your main interface into the container namespace. If pasta cannot find an interface with the default route, it will select an interface if there is only one interface with a valid route. If you do not have a default route and several interfaces have defined routes, pasta will be unable to figure out the correct interface and it will fail to start. To specify the interface, use <b>-i</b> option to pasta. A default set of pasta options can be set in <b>containers.conf(5)</b> under the <b>[network]</b> section with the <b>pasta_options</b> key.</p>

<p>The default rootless networking tool can be selected in <b>containers.conf(5)</b> under the <b>[network]</b> section with <b>default_rootless_network_cmd</b>, which can be set to <b>pasta</b> (default) or <b>slirp4netns</b>.</p>
 <h3>Slirp4netns</h3>
<p>Slirp4netns uses 10.0.2.0/24 for its default network. This can also be changed in <b>containers.conf(5)</b> but under the <b>[engine]</b> section. Use the <b>network_cmd_options</b> key and add <b>[&quot;cidr=X.X.X.X/24&quot;]</b> as a value. Note that slirp4netns needs a network prefix size between 1 and 25. This option accepts an array, so more options can be added in a comma-separated string as described on the <b>podman-network-create(1)</b> man page. To change the CIDR for just one container, specify it on the cli using the <b>--network</b> option like this: <b>--network slirp4netns:cidr=192.168.1.0/24</b>.</p>
 <h3>Podman network create</h3>
<p>When a new network is created with a <b>podman network create</b> command, and no subnet is given with the --subnet option, Podman starts picking a free subnet from 10.89.0.0/24 to 10.255.255.0/24. Use the <b>default_subnet_pools</b> option under the <b>[network]</b> section in <b>containers.conf(5)</b> to change the range and/or size that is assigned by default.</p>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-network-create(1)</b>, <b>containers.conf(5)</b></p>
