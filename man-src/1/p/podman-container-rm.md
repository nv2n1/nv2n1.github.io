---
title: "podman-container-rm(1)"
name: "podman-container-rm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-rm/"
description: "podman-rm – Remove one or more containers"
---

<p>podman-rm – Remove one or more containers</p>
 <h2>SYNOPSIS</h2>
<p>podman rm [options] container</p><p>podman container rm [options] container</p><h2>DESCRIPTION</h2>
<p><b>podman rm</b> removes one or more containers from the host. The container name or ID can be used. This does not remove images. Running or unusable containers are not removed without the <b>-f</b> option.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Remove all containers. Can be used in conjunction with <b>-f</b> as well.</p>
 <h3><b>--cidfile</b>=<i>file</i></h3>
<p>Read container ID from the specified <i>file</i> and rm the container. Can be specified multiple times.</p>

<p>Command does not fail when <i>file</i> is missing and user specified --ignore.</p>
 <h3><b>--depend</b></h3>
<p>Remove selected container and recursively remove all containers that depend on it.</p>
 <h3><b>--filter</b>, <b>-f</b>=<i>filter</i></h3>
<p>Filter what containers rm. Multiple filters can be given with multiple uses of the --filter flag. Filters with the same key work inclusive with the only exception being <b>label</b> which is exclusive. Filters with different keys always work exclusive.</p>

<p>Valid filters are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Filter</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>id</td> <td>[ID] Container's ID (CID prefix match by default; accepts regex)</td> </tr> <tr> <td>name</td> <td>[Name] Container's name (accepts regex)</td> </tr> <tr> <td>label</td> <td>[Key] or [Key=Value] Label assigned to a container</td> </tr> <tr> <td>label!</td> <td>[Key] or [Key=Value] Label NOT assigned to a container</td> </tr> <tr> <td>exited</td> <td>[Int] Container's exit code</td> </tr> <tr> <td>status</td> <td>[Status] Container's status: 'created', 'initialized', 'exited', 'paused', 'running', 'unknown'</td> </tr> <tr> <td>ancestor</td> <td>[ImageName] Image or descendant used to create container (accepts regex)</td> </tr> <tr> <td>before</td> <td>[ID] or [Name] Containers created before this container</td> </tr> <tr> <td>since</td> <td>[ID] or [Name] Containers created since this container</td> </tr> <tr> <td>volume</td> <td>[VolumeName] or [MountpointDestination] Volume mounted in container</td> </tr> <tr> <td>health</td> <td>[Status] healthy or unhealthy</td> </tr> <tr> <td>pod</td> <td>[Pod] name or full or partial ID of pod</td> </tr> <tr> <td>network</td> <td>[Network] name or full ID of network</td> </tr> <tr> <td>restart-policy</td> <td>[Policy] Container's restart policy (e.g., 'no', 'on-failure', 'always', 'unless-stopped')</td> </tr> <tr> <td>until</td> <td>[DateTime] Containers created before the given duration or time.</td> </tr> <tr> <td>command</td> <td>[Command] the command the container is executing, only argv[0] is taken</td> </tr> <tr> <td>should-start-on-boot</td> <td>[Bool] Containers that need to be restarted after system reboot. True for containers with restart policy 'always', or 'unless-stopped' that were not explicitly stopped by the user</td> </tr>
</table>
 <h3><b>--force</b>, <b>-f</b></h3>
<p>Force the removal of running and paused containers. Forcing a container removal also removes containers from container storage even if the container is not known to Podman. For example, containers that are created by different container engines like Buildah. In addition, forcing can be used to remove unusable containers, e.g. containers whose OCI runtime has become unavailable.</p>
 <h3><b>--ignore</b>, <b>-i</b></h3>
<p>Ignore errors when specified containers are not in the container store. A user might have decided to manually remove a container which leads to a failure during the ExecStop directive of a systemd service referencing that container.</p>

<p>Further ignore when the specified <b>--cidfile</b> does not exist as it may have already been removed along with the container.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--time</b>, <b>-t</b>=<i>seconds</i></h3>
<p>Seconds to wait before forcibly stopping the container. Use -1 for infinite wait.</p>

<p>The --force option must be specified to use the --time option.</p>
 <h3><b>--volumes</b>, <b>-v</b></h3>
<p>Remove anonymous volumes associated with the container. This does not include named volumes created with <b>podman volume create</b>, or the <b>--volume</b> option of <b>podman run</b> and <b>podman create</b>.</p>
 <h2>EXAMPLES</h2>
<p>Remove container with a given name:</p>

<pre>$ podman rm mywebserver
</pre>

<p>Remove container with a given name and all of the containers that depend on it:</p>

<pre>$ podman rm --depend mywebserver
</pre>

<p>Remove multiple containers with given names or IDs:</p>

<pre>$ podman rm mywebserver myflaskserver 860a4b23
</pre>

<p>Remove multiple containers with IDs read from files:</p>

<pre>$ podman rm --cidfile ./cidfile-1 --cidfile /home/user/cidfile-2
</pre>

<p>Forcibly remove container with a given ID:</p>

<pre>$ podman rm -f 860a4b23
</pre>

<p>Remove all containers regardless of the run state:</p>

<pre>$ podman rm -f -a
</pre>

<p>Forcibly remove the last created container. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines):</p>

<pre>$ podman rm -f --latest
</pre>

<p>Remove by name:</p>

<pre>$ podman rm --filter name=test-alpine
34f997d354017a0076402c3a79245a5b8bd11b597c84385bec25ae8941fd5238
</pre>

<p>Remove by label:</p>

<pre>$ podman rm --filter label=app=frontend
5a3694a13436168ea99490e74b489566c646d6a0db29868f57113298110d1b1c
</pre>

<p>Remove by status:</p>

<pre>$ podman rm --filter status=exited
4a3332649ed8bec1e0d82e113074b9a13d45582007aeac969c005992cc480a73
f8e85f84a749b205fb602895afa6ec8a866045ff27b82f843033712c8b93a2c9
7d17e850c9b172f11a3e20bab81da6fc694c35c2dc38d84083eb57869dcaca63
47972eb04aa7c77705b597a929957d1e8a392e00b44c0a2a7f88a01f9f860d11
</pre>

<p>Remove by ancestor:</p>

<pre>$ podman rm --filter ancestor=nginx
8a7668cdec27664559a7da55ed5cda101f904441f7245e248218580656b2bae3
0d297b336bf31d141c7720a791c45dafdb8b5033deaab12f29b88e5bff6b122d
134475ac5140687d1eefff19f937dc24755f6c18e37e11d61b1084b59f1bdbe2
</pre>

<p>Remove by volume:</p>

<pre>$ podman rm --filter volume=web-vol
b3f4d4c6a67e2ef1e089efdc8ff3a47dba008eb0ff1e53ae60f59279cb43f9ba
</pre>

<p>Remove by network:</p>

<pre>$ podman rm --filter network=web-net
1c057cac90c0512df86197599eef5a9485afc900b1ade03c9739fa24c360bbda
</pre>

<p>Remove containers ignoring errors if they don't exist :</p>

<pre>$ podman rm --ignore mycontainer1 mycontainer2 nonexistent-container
mycontainer1
mycontainer2
</pre>
 <h2>Exit Status</h2>
<p><b>0</b> All specified containers removed</p>

<p><b>1</b> One of the specified containers did not exist, and no other failures</p>

<p><b>2</b> One of the specified containers is paused or running</p>

<p><b>125</b> The command fails for any other reason</p>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b></p>
 <h2>HISTORY</h2>
<p>August 2017, Originally compiled by Ryan Cole rycole@redhat.com ⟨mailto:rycole@redhat.com⟩</p>
