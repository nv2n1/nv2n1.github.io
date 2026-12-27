---
title: "podman-machine(1)"
name: "podman-machine"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-machine/"
description: "podman-machine – Manage Podman's virtual machine"
---

<p>podman-machine – Manage Podman's virtual machine</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman machine subcommand</code></pre><h2>DESCRIPTION</h2>
<p><b>podman machine</b> is a set of subcommands that manage Podman's virtual machine.</p>

<p>Podman on MacOS and Windows requires a virtual machine. This is because containers are Linux - containers do not run on any other OS because containers' core functionality are tied to the Linux kernel. Podman machine must be used to manage MacOS and Windows machines, but can be optionally used on Linux.</p>

<p>All <b>podman machine</b> commands are rootless only.</p>

<p>NOTE: The podman-machine configuration file is managed under the <b>$XDG_CONFIG_HOME/containers/podman/machine/</b> directory. Changing the <b>$XDG_CONFIG_HOME</b> environment variable while the machines are running can lead to unexpected behavior.</p>

<p>Podman machine behaviour can be modified via the [machine] section in the containers.conf(5) file.</p>
 <h2>SUBCOMMANDS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Command</b></td> <td><b>Man Page</b></td> <td><b>Description</b></td> </tr> <tr> <td>cp</td> <td>podman-machine-cp(1)</td> <td>Securely copy contents between the host and the virtual machine</td> </tr> <tr> <td>info</td> <td>podman-machine-info(1)</td> <td>Display machine host info</td> </tr> <tr> <td>init</td> <td>podman-machine-init(1)</td> <td>Initialize a new virtual machine</td> </tr> <tr> <td>inspect</td> <td>podman-machine-inspect(1)</td> <td>Inspect one or more virtual machines</td> </tr> <tr> <td>list</td> <td>podman-machine-list(1)</td> <td>List virtual machines</td> </tr> <tr> <td>os</td> <td>podman-machine-os(1)</td> <td>Manage a Podman virtual machine's OS</td> </tr> <tr> <td>reset</td> <td>podman-machine-reset(1)</td> <td>Reset Podman machines and environment</td> </tr> <tr> <td>rm</td> <td>podman-machine-rm(1)</td> <td>Remove a virtual machine</td> </tr> <tr> <td>set</td> <td>podman-machine-set(1)</td> <td>Set a virtual machine setting</td> </tr> <tr> <td>ssh</td> <td>podman-machine-ssh(1)</td> <td>SSH into a virtual machine</td> </tr> <tr> <td>start</td> <td>podman-machine-start(1)</td> <td>Start a virtual machine</td> </tr> <tr> <td>stop</td> <td>podman-machine-stop(1)</td> <td>Stop a virtual machine</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-machine-cp(1)</b>, <b>podman-machine-info(1)</b>, <b>podman-machine-init(1)</b>, <b>podman-machine-list(1)</b>, <b>podman-machine-os(1)</b>, <b>podman-machine-rm(1)</b>, <b>podman-machine-ssh(1)</b>, <b>podman-machine-start(1)</b>, <b>podman-machine-stop(1)</b>, <b>podman-machine-inspect(1)</b>, <b>podman-machine-reset(1)</b>, <b>containers.conf(5)</b></p>
 <h3>Troubleshooting</h3>
<p>See podman-troubleshooting(7) for solutions to common issues.</p>
 <h2>HISTORY</h2>
<p>March 2021, Originally compiled by Ashley Cui acui@redhat.com ⟨mailto:acui@redhat.com⟩</p>
