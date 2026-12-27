---
title: "podman-container-init(1)"
name: "podman-container-init"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-init/"
description: "podman-init – Initialize one or more containers"
---

<p>podman-init – Initialize one or more containers</p>
 <h2>SYNOPSIS</h2>
<p>podman init [options] container [container...]</p><p>podman container init [options] container [container...]</p><h2>DESCRIPTION</h2>
<p>Initialize one or more containers. You may use container IDs or names as input. Initializing a container performs all tasks necessary for starting the container (mounting filesystems, creating an OCI spec, initializing the container network) but does not start the container. If a container is not initialized, the <b>podman start</b> and <b>podman run</b> commands initialize it automatically prior to starting it. This command is intended to be used for inspecting a container's filesystem or OCI spec prior to starting it. This can be used to inspect the container before it runs, or debug why a container is failing to run.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Initialize all containers. Containers that have already initialized (including containers that have been started and are running) are ignored.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h2>EXAMPLES</h2>
<p>Initialize specified container with a given ID.</p>

<pre>$ podman init 35480fc9d568
</pre>

<p>Initialize specified container with a given name.</p>

<pre>$ podman init test1
</pre>

<p>Initialize the latest container. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>

<pre>$ podman init --latest
</pre>

<p>Initialize all containers.</p>

<pre>$ podman init --all
9d2629dda7b9d4ca35c1fc63fa56592a08b9d5ab988b4301fddf16b623f676cc
a9b78bcac97e131236930e3fa0be576e95ab89c96a7cb6fb1c821b772db9f623
9db345273719c14bc254f90ef2df24779193b42d68b1364c0914ca6f76cf5e9c
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-start(1)</b></p>
 <h2>HISTORY</h2>
<p>April 2019, Originally compiled by Matthew Heon mheon@redhat.com ⟨mailto:mheon@redhat.com⟩</p>
