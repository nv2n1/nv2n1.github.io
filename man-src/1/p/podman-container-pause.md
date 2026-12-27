---
title: "podman-container-pause(1)"
name: "podman-container-pause"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-pause/"
description: "podman-pause – Pause one or more containers"
---

<p>podman-pause – Pause one or more containers</p>
 <h2>SYNOPSIS</h2>
<p>podman pause [options] [container...]</p><p>podman container pause [options] [container...]</p><h2>DESCRIPTION</h2>
<p>Pauses all the processes in one or more containers. You may use container IDs or names as input.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Pause all running containers.</p>
 <h3><b>--cidfile</b>=<i>file</i></h3>
<p>Read container ID from the specified <i>file</i> and pause the container. Can be specified multiple times.</p>
 <h3><b>--filter</b>, <b>-f</b>=<i>filter</i></h3>
<p>Filter what containers pause. Multiple filters can be given with multiple uses of the --filter flag. Filters with the same key work inclusive with the only exception being <b>label</b> which is exclusive. Filters with different keys always work exclusive.</p>

<p>Valid filters are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Filter</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>id</td> <td>[ID] Container's ID (CID prefix match by default; accepts regex)</td> </tr> <tr> <td>name</td> <td>[Name] Container's name (accepts regex)</td> </tr> <tr> <td>label</td> <td>[Key] or [Key=Value] Label assigned to a container</td> </tr> <tr> <td>label!</td> <td>[Key] or [Key=Value] Label NOT assigned to a container</td> </tr> <tr> <td>exited</td> <td>[Int] Container's exit code</td> </tr> <tr> <td>status</td> <td>[Status] Container's status: 'created', 'initialized', 'exited', 'paused', 'running', 'unknown'</td> </tr> <tr> <td>ancestor</td> <td>[ImageName] Image or descendant used to create container (accepts regex)</td> </tr> <tr> <td>before</td> <td>[ID] or [Name] Containers created before this container</td> </tr> <tr> <td>since</td> <td>[ID] or [Name] Containers created since this container</td> </tr> <tr> <td>volume</td> <td>[VolumeName] or [MountpointDestination] Volume mounted in container</td> </tr> <tr> <td>health</td> <td>[Status] healthy or unhealthy</td> </tr> <tr> <td>pod</td> <td>[Pod] name or full or partial ID of pod</td> </tr> <tr> <td>network</td> <td>[Network] name or full ID of network</td> </tr> <tr> <td>restart-policy</td> <td>[Policy] Container's restart policy (e.g., 'no', 'on-failure', 'always', 'unless-stopped')</td> </tr> <tr> <td>until</td> <td>[DateTime] Containers created before the given duration or time.</td> </tr> <tr> <td>command</td> <td>[Command] the command the container is executing, only argv[0] is taken</td> </tr> <tr> <td>should-start-on-boot</td> <td>[Bool] Containers that need to be restarted after system reboot. True for containers with restart policy 'always', or 'unless-stopped' that were not explicitly stopped by the user</td> </tr>
</table>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h2>EXAMPLE</h2>
<p>Pause specified container:</p>

<pre>podman pause mywebserver
</pre>

<p>Pause container by partial container ID:</p>

<pre>podman pause 860a4b23
</pre>

<p>Pause all <b>running</b> containers:</p>

<pre>podman pause --all
</pre>

<p>Pause container using ID specified in given files:</p>

<pre>podman pause --cidfile /home/user/cidfile-1
podman pause --cidfile /home/user/cidfile-1 --cidfile ./cidfile-2
</pre>

<p>Pause the latest container. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines):</p>

<pre>podman pause --latest
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-unpause(1)</b></p>
 <h2>HISTORY</h2>
<p>September 2017, Originally compiled by Dan Walsh dwalsh@redhat.com ⟨mailto:dwalsh@redhat.com⟩</p>
