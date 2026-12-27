---
title: "podman-pod-stop(1)"
name: "podman-pod-stop"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-pod-stop/"
description: "podman-pod-stop – Stop one or more pods"
---

<p>podman-pod-stop – Stop one or more pods</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman pod stop [options] pod ...</code></pre><h2>DESCRIPTION</h2>
<p>Stop containers in one or more pods. You may use pod IDs or names as input.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Stops all pods</p>
 <h3><b>--ignore</b>, <b>-i</b></h3>
<p>Ignore errors when specified pods are not in the container store. A user might have decided to manually remove a pod which leads to a failure during the ExecStop directive of a systemd service referencing that pod.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the pod name or ID, use the last created pod. Note: the last started pod can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--pod-id-file</b>=<i>file</i></h3>
<p>Read pod ID from the specified <i>file</i> and stop the pod. Can be specified multiple times.</p>
 <h3><b>--time</b>, <b>-t</b>=<i>seconds</i></h3>
<p>Seconds to wait before forcibly stopping running containers within the pod. Use -1 for infinite wait.</p>
 <h2>EXAMPLE</h2>
<p>Stop pod with a given name.</p>

<pre>$ podman pod stop mywebserverpod
cc8f0bea67b1a1a11aec1ecd38102a1be4b145577f21fc843c7c83b77fc28907
</pre>

<p>Stop multiple pods with given IDs.</p>

<pre>$ podman pod stop 490eb 3557fb
490eb241aaf704d4dd2629904410fe4aa31965d9310a735f8755267f4ded1de5
3557fbea6ad61569de0506fe037479bd9896603c31d3069a6677f23833916fab
</pre>

<p>Stop the last created pod. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>

<pre>$ podman pod stop --latest
3557fbea6ad61569de0506fe037479bd9896603c31d3069a6677f23833916fab
</pre>

<p>Stop all pods.</p>

<pre>$ podman pod stop --all
19456b4cd557eaf9629825113a552681a6013f8c8cad258e36ab825ef536e818
3557fbea6ad61569de0506fe037479bd9896603c31d3069a6677f23833916fab
490eb241aaf704d4dd2629904410fe4aa31965d9310a735f8755267f4ded1de5
70c358daecf71ef9be8f62404f926080ca0133277ef7ce4f6aa2d5af6bb2d3e9
cc8f0bea67b1a1a11aec1ecd38102a1be4b145577f21fc843c7c83b77fc28907
</pre>

<p>Stop two pods via --pod-id-file.</p>

<pre>$ podman pod stop --pod-id-file file1 --pod-id-file file2
19456b4cd557eaf9629825113a552681a6013f8c8cad258e36ab825ef536e818
cc8f0bea67b1a1a11aec1ecd38102a1be4b145577f21fc843c7c83b77fc28907
</pre>

<p>Stop all pods with a timeout of 1 second.</p>

<pre>$ podman pod stop -a -t 1
3557fbea6ad61569de0506fe037479bd9896603c31d3069a6677f23833916fab
490eb241aaf704d4dd2629904410fe4aa31965d9310a735f8755267f4ded1de5
70c358daecf71ef9be8f62404f926080ca0133277ef7ce4f6aa2d5af6bb2d3e9
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-pod(1)</b>, <b>podman-pod-start(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2018, Originally compiled by Peter Hunt pehunt@redhat.com ⟨mailto:pehunt@redhat.com⟩</p>
