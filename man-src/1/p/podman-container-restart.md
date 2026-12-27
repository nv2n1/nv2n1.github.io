---
title: "podman-container-restart(1)"
name: "podman-container-restart"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-restart/"
description: "podman-restart – Restart one or more containers"
---

<p>podman-restart – Restart one or more containers</p>
 <h2>SYNOPSIS</h2>
<p>podman restart [options] container ...</p><p>podman container restart [options] container ...</p><h2>DESCRIPTION</h2>
<p>The restart command allows containers to be restarted using their ID or name. Running containers are stopped and restarted. Stopped containers are started.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Restart all containers regardless of their current state.</p>
 <h3><b>--cidfile</b></h3>
<p>Read container ID from the specified file and restart the container. Can be specified multiple times.</p>
 <h3><b>--filter</b>, <b>-f</b>=<i>filter</i></h3>
<p>Filter what containers restart. Multiple filters can be given with multiple uses of the --filter flag. Filters with the same key work inclusive with the only exception being <b>label</b> which is exclusive. Filters with different keys always work exclusive.</p>

<p>Valid filters are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Filter</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>id</td> <td>[ID] Container's ID (CID prefix match by default; accepts regex)</td> </tr> <tr> <td>name</td> <td>[Name] Container's name (accepts regex)</td> </tr> <tr> <td>label</td> <td>[Key] or [Key=Value] Label assigned to a container</td> </tr> <tr> <td>label!</td> <td>[Key] or [Key=Value] Label NOT assigned to a container</td> </tr> <tr> <td>exited</td> <td>[Int] Container's exit code</td> </tr> <tr> <td>status</td> <td>[Status] Container's status: 'created', 'initialized', 'exited', 'paused', 'running', 'unknown'</td> </tr> <tr> <td>ancestor</td> <td>[ImageName] Image or descendant used to create container (accepts regex)</td> </tr> <tr> <td>before</td> <td>[ID] or [Name] Containers created before this container</td> </tr> <tr> <td>since</td> <td>[ID] or [Name] Containers created since this container</td> </tr> <tr> <td>volume</td> <td>[VolumeName] or [MountpointDestination] Volume mounted in container</td> </tr> <tr> <td>health</td> <td>[Status] healthy or unhealthy</td> </tr> <tr> <td>pod</td> <td>[Pod] name or full or partial ID of pod</td> </tr> <tr> <td>network</td> <td>[Network] name or full ID of network</td> </tr> <tr> <td>restart-policy</td> <td>[Policy] Container's restart policy (e.g., 'no', 'on-failure', 'always', 'unless-stopped')</td> </tr> <tr> <td>until</td> <td>[DateTime] Containers created before the given duration or time.</td> </tr> <tr> <td>command</td> <td>[Command] the command the container is executing, only argv[0] is taken</td> </tr> <tr> <td>should-start-on-boot</td> <td>[Bool] Containers that need to be restarted after system reboot. True for containers with restart policy 'always', or 'unless-stopped' that were not explicitly stopped by the user</td> </tr>
</table>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--running</b></h3>
<p>Restart all containers that are already in the <i>running</i> state.</p>
 <h3><b>--time</b>, <b>-t</b>=<i>seconds</i></h3>
<p>Seconds to wait before forcibly stopping the container. Use -1 for infinite wait.</p>
 <h2>EXAMPLES</h2>
<p>Restart the latest container.</p>

<pre>$ podman restart -l
ec588fc80b05e19d3006bf2e8aa325f0a2e2ff1f609b7afb39176ca8e3e13467
</pre>

<p>Restart a specific container by partial container ID.</p>

<pre>$ podman restart ff6cf1
ff6cf1e5e77e6dba1efc7f3fcdb20e8b89ad8947bc0518be1fcb2c78681f226f
</pre>

<p>Restart two containers by name with a timeout of 4 seconds.</p>

<pre>$ podman restart --time 4 test1 test2
c3bb026838c30e5097f079fa365c9a4769d52e1017588278fa00d5c68ebc1502
17e13a63081a995136f907024bcfe50ff532917988a152da229db9d894c5a9ec
</pre>

<p>Restart all running containers.</p>

<pre>$ podman restart --running
</pre>

<p>Restart all containers.</p>

<pre>$ podman restart --all
</pre>

<p>Restart container using ID specified in a given files.</p>

<pre>$ podman restart --cidfile /home/user/cidfile-1
$ podman restart --cidfile /home/user/cidfile-1 --cidfile ./cidfile-2
</pre>

<p>Restart container by name.</p>

<pre>$ podman restart --filter name=id-name-test
</pre>

<p>Restart container by label.</p>

<pre>$ podman restart --filter label=app=label-test
</pre>

<p>Restart container by exit code.</p>

<pre>$ podman restart --filter exited=0
</pre>

<p>Restart container by status.</p>

<pre>$ podman restart --filter status=running
</pre>

<p>Restart container by ancestor image.</p>

<pre>$ podman restart --filter ancestor=nginx
</pre>

<p>Restart containers created before another.</p>

<pre>$ podman restart --filter before=second
</pre>

<p>Restart containers created since another.</p>

<pre>$ podman restart --filter since=first
</pre>

<p>Restart container by volume.</p>

<pre>$ podman restart --filter volume=vol-filter
</pre>

<p>Restart containers in a pod.</p>

<pre>$ podman restart --filter pod=mypod
</pre>

<p>Restart container by network.</p>

<pre>$ podman restart --filter network=net-filter
</pre>

<p>Restart containers created until time.</p>

<pre>$ podman restart --filter until=10s
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b></p>
 <h2>HISTORY</h2>
<p>March 2018, Originally compiled by Matt Heon mheon@redhat.com ⟨mailto:mheon@redhat.com⟩</p>
