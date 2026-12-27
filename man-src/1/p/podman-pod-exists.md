---
title: "podman-pod-exists(1)"
name: "podman-pod-exists"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-pod-exists/"
description: "podman-pod-exists – Check if a pod exists in local storage"
---

<p>podman-pod-exists – Check if a pod exists in local storage</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman pod exists pod</code></pre><h2>DESCRIPTION</h2>
<p><b>podman pod exists</b> checks if a pod exists in local storage. The <b>ID</b> or <b>Name</b> of the pod may be used as input. Podman returns an exit code of <b>0</b> when the pod is found. A <b>1</b> is returned otherwise. An exit code of <b>125</b> indicates there was an issue accessing the local storage.</p>
 <h2>EXAMPLES</h2>
<p>Check if specified pod exists in local storage (the pod does actually exist):</p>

<pre>$ sudo podman pod exists web; echo $?
0
</pre>

<p>Check if specified pod exists in local storage (the pod does not actually exist):</p>

<pre>$ sudo podman pod exists backend; echo $?
1
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-pod(1)</b></p>
 <h2>HISTORY</h2>
<p>December 2018, Originally compiled by Brent Baude (bbaude at redhat dot com)</p>
