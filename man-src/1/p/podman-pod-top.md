---
title: "podman-pod-top(1)"
name: "podman-pod-top"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-pod-top/"
description: "podman-pod-top – Display the running processes of containers in a pod"
---

<p>podman-pod-top – Display the running processes of containers in a pod</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman pod top [options] pod [format-descriptors]</code></pre><h2>DESCRIPTION</h2>
<p>Display the running processes of containers in a pod. The <i>format-descriptors</i> are ps (1) compatible AIX format descriptors but extended to print additional information, such as the seccomp mode or the effective capabilities of a given process. The descriptors can either be passed as separate arguments or as a single comma-separated argument.</p>
 <h2>OPTIONS</h2> <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the pod name or ID, use the last created pod. Note: the last started pod can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h2>FORMAT DESCRIPTORS</h2>
<p>For a full list of available descriptors, see podman-top(1)</p>
 <h2>EXAMPLES</h2>
<p>Print top data for the specified pod. By default, <b>podman-pod-top</b> prints data similar to <b>ps -ef</b>:</p>

<pre>$ podman pod top b031293491cc
USER   PID   PPID   %CPU    ELAPSED             TTY   TIME   COMMAND
root   1     0      0.000   2h5m38.737137571s   ?     0s     top
root   8     0      0.000   2h5m15.737228361s   ?     0s     top
</pre>

<p>The output can be controlled by specifying format descriptors as arguments after the pod.</p>

<p>Print the pod top data fields pid,seccomp, args and %C on the latest pod created. (This -l option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>

<pre>$ podman pod top -l pid seccomp args %C
PID   SECCOMP   COMMAND   %CPU
1     filter    top       0.000
1     filter    /bin/sh   0.000
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-pod(1)</b>, <b><a href="/docs/linux/man/1-ps/">ps</a>(1)</b>, <b><a href="/docs/linux/man/2-seccomp/">seccomp</a>(2)</b>, <b><a href="/docs/linux/man/5-proc/">proc</a>(5)</b>, <b><a href="/docs/linux/man/7-capabilities/">capabilities</a>(7)</b></p>
 <h2>HISTORY</h2>
<p>August 2018, Originally compiled by Peter Hunt pehunt@redhat.com ⟨mailto:pehunt@redhat.com⟩</p>
