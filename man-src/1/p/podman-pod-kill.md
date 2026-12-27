---
title: "podman-pod-kill(1)"
name: "podman-pod-kill"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-pod-kill/"
description: "podman-pod-kill – Kill the main process of each container in one or more pods"
---

<p>podman-pod-kill – Kill the main process of each container in one or more pods</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman pod kill [options] pod ...</code></pre><h2>DESCRIPTION</h2>
<p>The main process of each container inside the pods specified is sent SIGKILL, or any signal specified with option --signal.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Sends signal to all containers associated with a pod.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the pod name or ID, use the last created pod. Note: the last started pod can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--signal</b>, <b>-s</b>=<b>signal</b></h3>
<p>Signal to send to the containers in the pod. For more information on Linux signals, refer to <i><a href="/docs/linux/man/7-signal/">signal</a>(7)</i>. The default is <b>SIGKILL</b>.</p>
 <h2>EXAMPLE</h2>
<p>Kill pod with a given name:</p>

<pre>podman pod kill mywebserver
</pre>

<p>Kill pod with a given ID:</p>

<pre>podman pod kill 860a4b23
</pre>

<p>Terminate pod by sending <b>TERM</b> signal:</p>

<pre>podman pod kill --signal TERM 860a4b23
</pre>

<p>Kill the latest pod. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines):</p>

<pre>podman pod kill --latest
</pre>

<p>Terminate all pods by sending <b>KILL</b> signal:</p>

<pre>podman pod kill --all
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-pod(1)</b>, <b>podman-pod-stop(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2018, Originally compiled by Peter Hunt pehunt@redhat.com ⟨mailto:pehunt@redhat.com⟩</p>
