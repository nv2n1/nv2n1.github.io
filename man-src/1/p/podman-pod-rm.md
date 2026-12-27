---
title: "podman-pod-rm(1)"
name: "podman-pod-rm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-pod-rm/"
description: "podman-pod-rm – Remove one or more stopped pods and containers"
---

<p>podman-pod-rm – Remove one or more stopped pods and containers</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman pod rm [options] pod</code></pre><h2>DESCRIPTION</h2>
<p><b>podman pod rm</b> removes one or more stopped pods and their containers from the host. The pod name or ID can be used. The -f option stops all containers and then removes them before removing the pod. If all containers added by the user are in an exited state, the pod is removed.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Remove all pods. Can be used in conjunction with -f as well.</p>
 <h3><b>--force</b>, <b>-f</b></h3>
<p>Stop running containers and delete all stopped containers before removal of pod.</p>
 <h3><b>--ignore</b>, <b>-i</b></h3>
<p>Ignore errors when specified pods are not in the container store. A user might have decided to manually remove a pod which leads to a failure during the ExecStop directive of a systemd service referencing that pod.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the pod name or ID, use the last created pod. Note: the last started pod can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--pod-id-file</b>=<i>file</i></h3>
<p>Read pod ID from the specified <i>file</i> and rm the pod. Can be specified multiple times.</p>

<p>If specified, the pod-id-file is removed along with the pod.</p>
 <h3><b>--time</b>, <b>-t</b>=<i>seconds</i></h3>
<p>Seconds to wait before forcibly stopping running containers within the pod. Use -1 for infinite wait.</p>

<p>The --force option must be specified to use the --time option.</p>
 <h2>EXAMPLE</h2>
<p>Remove pod with a given name:</p>

<pre>podman pod rm mywebserverpod
</pre>

<p>Remove multiple pods with given names and/or IDs:</p>

<pre>podman pod rm mywebserverpod myflaskserverpod 860a4b23
</pre>

<p>Forcefully remove pod with a given ID:</p>

<pre>podman pod rm -f 860a4b23
</pre>

<p>Forcefully remove all pods:</p>

<pre>podman pod rm -f -a
podman pod rm -fa
</pre>

<p>Remove pod using ID specified in a given file:</p>

<pre>podman pod rm --pod-id-file /path/to/id/file
</pre>
 <h2>Exit Status</h2>
<p><b>0</b> All specified pods removed</p>

<p><b>1</b> One of the specified pods did not exist, and no other failures</p>

<p><b>2</b> One of the specified pods is attached to a container</p>

<p><b>125</b> The command fails for any other reason</p>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-pod(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2018, Originally compiled by Peter Hunt pehunt@redhat.com ⟨mailto:pehunt@redhat.com⟩</p>
