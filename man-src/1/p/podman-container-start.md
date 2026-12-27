---
title: "podman-container-start(1)"
name: "podman-container-start"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-start/"
description: "podman-start – Start one or more containers"
---

<p>podman-start – Start one or more containers</p>
 <h2>SYNOPSIS</h2>
<p>podman start [options] container ...</p><p>podman container start [options] container ...</p><h2>DESCRIPTION</h2>
<p>Start one or more containers using container IDs or names as input. The <i>attach</i> and <i>interactive</i> options cannot be used to override the <i>--tty</i> and <i>--interactive</i> options from when the container was created. Starting an already running container with the <i>--attach</i> option, Podman simply attaches to the container.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b></h3>
<p>Start all the containers, default is only running containers.</p>
 <h3><b>--attach</b>, <b>-a</b></h3>
<p>Attach container's STDOUT and STDERR. The default is false. This option cannot be used when starting multiple containers.</p>
 <h3><b>--detach-keys</b>=<i>sequence</i></h3>
<p>Specify the key sequence for detaching a container. Format is a single character <b>[a-Z]</b> or one or more <b>ctrl-&lt;value&gt;</b> characters where <b>&lt;value&gt;</b> is one of: <b>a-z</b>, <b>@</b>, <b>^</b>, <b>[</b>, <b>,</b> or <b>_</b>. Specifying &quot;&quot; disables this feature. The default is <i>ctrl-p,ctrl-q</i>.</p>

<p>This option can also be set in <b>containers.conf</b>(5) file.</p>
 <h3><b>--filter</b>, <b>-f</b>=<i>filter</i></h3>
<p>Filter what containers start. Multiple filters can be given with multiple uses of the --filter flag. Filters with the same key work inclusive with the only exception being <b>label</b> which is exclusive. Filters with different keys always work exclusive.</p>

<p>Valid filters are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Filter</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>id</td> <td>[ID] Container's ID (CID prefix match by default; accepts regex)</td> </tr> <tr> <td>name</td> <td>[Name] Container's name (accepts regex)</td> </tr> <tr> <td>label</td> <td>[Key] or [Key=Value] Label assigned to a container</td> </tr> <tr> <td>label!</td> <td>[Key] or [Key=Value] Label NOT assigned to a container</td> </tr> <tr> <td>exited</td> <td>[Int] Container's exit code</td> </tr> <tr> <td>status</td> <td>[Status] Container's status: 'created', 'initialized', 'exited', 'paused', 'running', 'unknown'</td> </tr> <tr> <td>ancestor</td> <td>[ImageName] Image or descendant used to create container (accepts regex)</td> </tr> <tr> <td>before</td> <td>[ID] or [Name] Containers created before this container</td> </tr> <tr> <td>since</td> <td>[ID] or [Name] Containers created since this container</td> </tr> <tr> <td>volume</td> <td>[VolumeName] or [MountpointDestination] Volume mounted in container</td> </tr> <tr> <td>health</td> <td>[Status] healthy or unhealthy</td> </tr> <tr> <td>pod</td> <td>[Pod] name or full or partial ID of pod</td> </tr> <tr> <td>network</td> <td>[Network] name or full ID of network</td> </tr> <tr> <td>restart-policy</td> <td>[Policy] Container's restart policy (e.g., 'no', 'on-failure', 'always', 'unless-stopped')</td> </tr> <tr> <td>until</td> <td>[DateTime] Containers created before the given duration or time.</td> </tr> <tr> <td>command</td> <td>[Command] the command the container is executing, only argv[0] is taken</td> </tr> <tr> <td>should-start-on-boot</td> <td>[Bool] Containers that need to be restarted after system reboot. True for containers with restart policy 'always', or 'unless-stopped' that were not explicitly stopped by the user</td> </tr>
</table>
 <h3><b>--interactive</b>, <b>-i</b></h3>
<p>When set to <b>true</b>, make stdin available to the contained process. If <b>false</b>, the stdin of the contained process is empty and immediately closed.</p>

<p>If attached, stdin is piped to the contained process. If detached, reading stdin will block until later attached.</p>

<p><b>Caveat:</b> Podman will consume input from stdin as soon as it becomes available, even if the contained process doesn't request it.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--sig-proxy</b></h3>
<p>Proxy received signals to the container process. SIGCHLD, SIGURG, SIGSTOP, and SIGKILL are not proxied.</p>

<p>The default is <b>true</b> when attaching, <b>false</b> otherwise.</p>
 <h2>EXAMPLE</h2>
<p>Start specified container:</p>

<pre>podman start mywebserver
</pre>

<p>Start multiple containers:</p>

<pre>podman start 860a4b231279 5421ab43b45
</pre>

<p>Start specified container in interactive mode with terminal attached:</p>

<pre>podman start --interactive --attach 860a4b231279
</pre>

<p>Start last created container in interactive mode (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines):</p>

<pre>podman start -i -l
</pre>

<p>Start containers by label:</p>

<pre>$ podman start --filter label=app=frontend
9351ccb3ef4272532bc0c188bd4f0ddfc2b0de217732cd108259ea126b014647
</pre>

<p>Start container by name:</p>

<pre>$ podman start --filter name=backend-app1
93308911bd4769cda03b75eb7f56588e862e0ea3568f25e1e3defa4138b9b973
</pre>

<p>Start containers by status:</p>

<pre>$ podman start --filter status=exited
f8e85f84a749b205fb602895afa6ec8a866045ff27b82f843033712c8b93a2c9
34f997d354017a0076402c3a79245a5b8bd11b597c84385bec25ae8941fd5238
47972eb04aa7c77705b597a929957d1e8a392e00b44c0a2a7f88a01f9f860d11
</pre>

<p>Start container by name:</p>

<pre>$ podman start --filter name=backend-app1
93308911bd4769cda03b75eb7f56588e862e0ea3568f25e1e3defa4138b9b973
</pre>

<p>Start containers by volume:</p>

<pre>$ podman start --filter volume=web-vol
4a3332649ed8bec1e0d82e113074b9a13d45582007aeac969c005992cc480a73
</pre>

<p>Start container by network:</p>

<pre>$ podman start --filter network=web-net
4a3332649ed8bec1e0d82e113074b9a13d45582007aeac969c005992cc480a73
f8e85f84a749b205fb602895afa6ec8a866045ff27b82f843033712c8b93a2c9
</pre>

<p>Start container by ancestor:</p>

<pre>$ podman start --filter ancestor=nginx
4a3332649ed8bec1e0d82e113074b9a13d45582007aeac969c005992cc480a73
47972eb04aa7c77705b597a929957d1e8a392e00b44c0a2a7f88a01f9f860d11
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b></p>
 <h2>HISTORY</h2>
<p>November 2018, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>
