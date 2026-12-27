---
title: "podman-pod-start(1)"
name: "podman-pod-start"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-pod-start/"
description: "podman-pod-start – Start one or more pods"
---

<p>podman-pod-start – Start one or more pods</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman pod start [options] pod ...</code></pre><h2>DESCRIPTION</h2>
<p>Start containers in one or more pods. You may use pod IDs or names as input. The pod must have a container attached to be started.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Starts all pods</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the pod name or ID, use the last created pod. Note: the last started pod can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--pod-id-file</b>=<i>file</i></h3>
<p>Read pod ID from the specified <i>file</i> and start the pod. Can be specified multiple times.</p>
 <h2>EXAMPLE</h2>
<p>Start pod with a given name:</p>

<pre>podman pod start mywebserverpod
</pre>

<p>Start pods with given IDs:</p>

<pre>podman pod start 860a4b23 5421ab4
</pre>

<p>Start the latest pod. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines):</p>

<pre>podman pod start --latest
</pre>

<p>Start all pods:</p>

<pre>podman pod start --all
</pre>

<p>Start pod using ID specified in a given file:</p>

<pre>podman pod start --pod-id-file /path/to/id/file
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-pod(1)</b>, <b>podman-pod-stop(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2018, Adapted from podman start man page by Peter Hunt pehunt@redhat.com ⟨mailto:pehunt@redhat.com⟩</p>
