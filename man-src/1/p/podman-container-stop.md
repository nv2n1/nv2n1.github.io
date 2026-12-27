---
title: "podman-container-stop(1)"
name: "podman-container-stop"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-stop/"
description: "podman-stop – Stop one or more running containers"
---

<p>podman-stop – Stop one or more running containers</p>
 <h2>SYNOPSIS</h2>
<p>podman stop [options] container ...</p><p>podman container stop [options] container ...</p><h2>DESCRIPTION</h2>
<p>Stops one or more containers using container IDs or names as input. The <b>--time</b> option specifies the number of seconds to wait before forcibly stopping the container after the stop command is issued to the container. The default is 10 seconds. By default, containers are stopped with SIGTERM and then SIGKILL after the timeout. The SIGTERM default can be overridden by the image used to create the container and also via command line when creating the container.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Stop all running containers. This does not include paused containers.</p>
 <h3><b>--cidfile</b>=<i>file</i></h3>
<p>Read container ID from the specified <i>file</i> and stop the container. Can be specified multiple times.</p>

<p>Command does not fail when <i>file</i> is missing and user specified --ignore.</p>
 <h3><b>--filter</b>, <b>-f</b>=<i>filter</i></h3>
<p>Filter what containers stop. Multiple filters can be given with multiple uses of the --filter flag. Filters with the same key work inclusive with the only exception being <b>label</b> which is exclusive. Filters with different keys always work exclusive.</p>

<p>Valid filters are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Filter</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>id</td> <td>[ID] Container's ID (CID prefix match by default; accepts regex)</td> </tr> <tr> <td>name</td> <td>[Name] Container's name (accepts regex)</td> </tr> <tr> <td>label</td> <td>[Key] or [Key=Value] Label assigned to a container</td> </tr> <tr> <td>label!</td> <td>[Key] or [Key=Value] Label NOT assigned to a container</td> </tr> <tr> <td>exited</td> <td>[Int] Container's exit code</td> </tr> <tr> <td>status</td> <td>[Status] Container's status: 'created', 'initialized', 'exited', 'paused', 'running', 'unknown'</td> </tr> <tr> <td>ancestor</td> <td>[ImageName] Image or descendant used to create container (accepts regex)</td> </tr> <tr> <td>before</td> <td>[ID] or [Name] Containers created before this container</td> </tr> <tr> <td>since</td> <td>[ID] or [Name] Containers created since this container</td> </tr> <tr> <td>volume</td> <td>[VolumeName] or [MountpointDestination] Volume mounted in container</td> </tr> <tr> <td>health</td> <td>[Status] healthy or unhealthy</td> </tr> <tr> <td>pod</td> <td>[Pod] name or full or partial ID of pod</td> </tr> <tr> <td>network</td> <td>[Network] name or full ID of network</td> </tr> <tr> <td>restart-policy</td> <td>[Policy] Container's restart policy (e.g., 'no', 'on-failure', 'always', 'unless-stopped')</td> </tr> <tr> <td>until</td> <td>[DateTime] Containers created before the given duration or time.</td> </tr> <tr> <td>command</td> <td>[Command] the command the container is executing, only argv[0] is taken</td> </tr> <tr> <td>should-start-on-boot</td> <td>[Bool] Containers that need to be restarted after system reboot. True for containers with restart policy 'always', or 'unless-stopped' that were not explicitly stopped by the user</td> </tr>
</table>
 <h3><b>--ignore</b>, <b>-i</b></h3>
<p>Ignore errors when specified containers are not in the container store. A user might have decided to manually remove a container which leads to a failure during the ExecStop directive of a systemd service referencing that container.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--time</b>, <b>-t</b>=<i>seconds</i></h3>
<p>Seconds to wait before forcibly stopping the container. Use -1 for infinite wait.</p>
 <h2>EXAMPLES</h2>
<p>Stop the specified container via its name.</p>

<pre>$ podman stop mywebserver
</pre>

<p>Stop the container via its id.</p>

<pre>$ podman stop 860a4b235279
</pre>

<p>Stop multiple containers.</p>

<pre>$ podman stop mywebserver 860a4b235279
</pre>

<p>Stop the container identified in the cidfile.</p>

<pre>$ podman stop --cidfile /home/user/cidfile-1
</pre>

<p>Stop the containers identified in the cidfiles.</p>

<pre>$ podman stop --cidfile /home/user/cidfile-1 --cidfile ./cidfile-2
</pre>

<p>Stop the specified container in 2 seconds.</p>

<pre>$ podman stop --time 2 860a4b235279
</pre>

<p>Stop all running containers.</p>

<pre>$ podman stop -a
</pre>

<p>Stop the last created container (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>

<pre>$ podman stop --latest
</pre>

<p>Stop by label.</p>

<pre>$ podman stop --filter label=app=frontend
9351ccb3ef4272532bc0c188bd4f0ddfc2b0de217732cd108259ea126b014647
</pre>

<p>Stop by name.</p>

<pre>$ podman stop --filter name=db-replica
6c2680da61d54690718ac3aecdb04a8aad95ae353e42cc942736823bd05c8a1d
</pre>

<p>Stop by role label.</p>

<pre>$ podman stop --filter label=role=primary
bb3ff91d969a8dc622d627e4a8d76c18bdbd417d317c5e7e66543c0b0c8ed1e8
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-rm(1)</b></p>
 <h2>HISTORY</h2>
<p>September 2018, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>
