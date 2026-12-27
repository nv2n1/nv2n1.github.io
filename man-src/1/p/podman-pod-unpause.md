---
title: "podman-pod-unpause(1)"
name: "podman-pod-unpause"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-pod-unpause/"
description: "podman-pod-unpause – Unpause one or more pods"
---

<p>podman-pod-unpause – Unpause one or more pods</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman pod unpause [options] pod ...</code></pre><h2>DESCRIPTION</h2>
<p>Unpauses all the paused processes in the containers of one or more pods. You may use pod IDs or names as input.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Unpause all pods.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the pod name or ID, unpause the last created pod. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h2>EXAMPLE</h2>
<p>Unpause pod with a given name:</p>

<pre>podman pod unpause mywebserverpod
</pre>

<p>Unpause pod with a given ID:</p>

<pre>podman pod unpause 860a4b23
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-pod(1)</b>, <b>podman-pod-pause(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2018, Originally compiled by Peter Hunt pehunt@redhat.com ⟨mailto:pehunt@redhat.com⟩</p>
