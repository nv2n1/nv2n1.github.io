---
title: "podman-container-exists(1)"
name: "podman-container-exists"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-exists/"
description: "podman-container-exists – Check if a container exists in local storage"
---

<p>podman-container-exists – Check if a container exists in local storage</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman container exists [options] container</code></pre><h2>DESCRIPTION</h2>
<p><b>podman container exists</b> checks if a container exists in local storage. The <i>container ID</i> or <i>name</i> is used as input. Podman returns an exit code of <b>0</b> when the container is found. A <b>1</b> is returned otherwise. An exit code of <b>125</b> indicates there was an issue accessing the local storage.</p>
 <h2>OPTIONS</h2> <h3><b>--external</b></h3>
<p>Check for external <i>containers</i> as well as Podman <i>containers</i>. These external <i>containers</i> are generally created via other container technology such as <b>Buildah</b> or <b>CRI-O</b>. <br/> The default is <b>false</b>.</p>

<p><b>-h</b>, <b>--help</b></p>

<p>Prints usage statement. <br/> The default is <b>false</b>.</p>
 <h2>EXAMPLES</h2>
<p>Check if a container called &quot;webclient&quot; exists in local storage. Here, the container does exist.</p>

<pre>$ podman container exists webclient
$ echo $?
0
</pre>

<p>Check if a container called &quot;webbackend&quot; exists in local storage. Here, the container does not exist.</p>

<pre>$ podman container exists webbackend
$ echo $?
1
</pre>

<p>Check if a container called &quot;ubi8-working-container&quot; created via Buildah exists in local storage. Here, the container does not exist.</p>

<pre>$ podman container exists --external ubi8-working-container
$ echo $?
1
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b></p>
 <h2>HISTORY</h2>
<p>November 2018, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>
