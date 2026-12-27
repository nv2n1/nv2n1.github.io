---
title: "podman-farm(1)"
name: "podman-farm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-farm/"
description: "podman-farm – Farm out builds to machines running podman for different architectures"
---

<p>podman-farm – Farm out builds to machines running podman for different architectures</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman farm subcommand</code></pre><h2>DESCRIPTION</h2>
<p>Farm out builds to machines running Podman for different architectures.</p>

<p>Manage farms by creating, updating, and removing them.</p>

<p>Note: All farm machines must have a minimum podman version of v4.9.0.</p>

<p>Podman manages the farms by writing and reading the <b>podman-connections.json</b> file located under <b>$XDG_CONFIG_HOME/containers</b> or if the env is not set it defaults to <b>$HOME/.config/containers</b>. Or the <b>PODMAN_CONNECTIONS_CONF</b> environment variable can be set to a full file path which podman will use instead. This file is managed by the podman commands and should never be edited by users directly. To manually configure the farms use the <b>[farm]</b> section in containers.conf.</p>

<p>If the ReadWrite column in the <b>podman farm list</b> output is set to true the farm is stored in the <b>podman-connections.json</b> file otherwise it is stored in containers.conf and can therefore not be edited with the <b>podman farm remove/update</b> commands. It can still be used with <b>podman farm build</b>.</p>
 <h2>COMMANDS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Command</b></td> <td><b>Man Page</b></td> <td><b>Description</b></td> </tr> <tr> <td>build</td> <td>podman-farm-build(1)</td> <td>Build images on farm nodes, then bundle them into a manifest list</td> </tr> <tr> <td>create</td> <td>podman-farm-create(1)</td> <td>Create a new farm</td> </tr> <tr> <td>list</td> <td>podman-farm-list(1)</td> <td>List the existing farms</td> </tr> <tr> <td>remove</td> <td>podman-farm-remove(1)</td> <td>Delete one or more farms</td> </tr> <tr> <td>update</td> <td>podman-farm-update(1)</td> <td>Update an existing farm</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2023, Originally compiled by Urvashi Mohnani (umohnani at redhat dot com)</p>
