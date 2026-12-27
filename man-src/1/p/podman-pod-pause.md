---
title: "podman-pod-pause(1)"
name: "podman-pod-pause"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-pod-pause/"
description: "podman-pod-pause – Pause one or more pods"
---

<p>podman-pod-pause – Pause one or more pods</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman pod pause [options] pod ...</code></pre><h2>DESCRIPTION</h2>
<p>Pauses all the running processes in the containers of one or more pods. You may use pod IDs or names as input.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Pause all pods.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the pod name or ID, pause the last created pod. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h2>EXAMPLES</h2>
<p>Pause a pod with a given name:</p>

<pre>$ podman pod pause mywebserverpod
</pre>

<p>Pause a pod with a given ID:</p>

<pre>$ podman pod pause 860a4b23
</pre>

<p>Pause all pods</p>

<pre>$ podman pod pause --all
817973d45404da08f1fe393a13c8eeb0948f4a259d8835f083370b4a63cb0431
0793d692719c8ef1f983fd29d7568e817c5a8e865e2b3925201a75dce24cfe80
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-pod(1)</b>, <b>podman-pod-unpause(1)</b>, <b>podman-pause(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2018, Originally compiled by Peter Hunt pehunt@redhat.com ⟨mailto:pehunt@redhat.com⟩</p>
