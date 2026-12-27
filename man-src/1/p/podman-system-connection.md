---
title: "podman-system-connection(1)"
name: "podman-system-connection"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-system-connection/"
description: "podman-system-connection – Manage the destination(s) for Podman service(s)"
---

<p>podman-system-connection – Manage the destination(s) for Podman service(s)</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman system connection subcommand</code></pre><h2>DESCRIPTION</h2>
<p>Manage the destination(s) for Podman service(s).</p>

<p>The user is prompted for the ssh login password or key file passphrase as required. The <b>ssh-agent</b> is supported if it is running.</p>

<p>Podman manages the system connection by writing and reading the <b>podman-connections.json</b> file located under <b>$XDG_CONFIG_HOME/containers</b> or if the env is not set it defaults to <b>$HOME/.config/containers</b>. Or the <b>PODMAN_CONNECTIONS_CONF</b> environment variable can be set to a full file path which podman will use instead. This file is managed by the podman commands and should never be edited by users directly. To manually configure the connections use <b>service_destinations</b> in containers.conf.</p>

<p>If the ReadWrite column in the <b>podman system connection list</b> output is set to true the connection is stored in the <b>podman-connections.json</b> file otherwise it is stored in containers.conf and can therefore not be edited with the <b>podman system connection</b> commands.</p>
 <h2>COMMANDS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Command</b></td> <td><b>Man Page</b></td> <td><b>Description</b></td> </tr> <tr> <td>add</td> <td>podman-system-connection-add(1)</td> <td>Record destination for the Podman service</td> </tr> <tr> <td>default</td> <td>podman-system-connection-default(1)</td> <td>Set named destination as default for the Podman service</td> </tr> <tr> <td>list</td> <td>podman-system-connection-list(1)</td> <td>List the destination for the Podman service(s)</td> </tr> <tr> <td>remove</td> <td>podman-system-connection-remove(1)</td> <td>Delete named destination</td> </tr> <tr> <td>rename</td> <td>podman-system-connection-rename(1)</td> <td>Rename the destination for Podman service</td> </tr>
</table>
 <h2>EXAMPLE</h2>
<p>List system connections:</p>

<pre>$ podman system connection list
Name URI                                           Identity	      Default  ReadWrite
devl ssh://root@example.com/run/podman/podman.sock ~/.ssh/id_rsa  true     true
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-system(1)</b></p>
 <h2>HISTORY</h2>
<p>June 2020, Originally compiled by Jhon Honce (jhonce at redhat dot com)</p>
