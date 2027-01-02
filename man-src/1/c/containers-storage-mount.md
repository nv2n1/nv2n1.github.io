---
title: "containers-storage-mount(1)"
name: "containers-storage-mount"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-mount/"
description: "containers-storage-mount – Mount a layer or a container's layer for manipulation"
---

<p>containers-storage-mount – Mount a layer or a container's layer for manipulation</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage mount [options [...]] layerOrContainerNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>Mounts a layer or a container's layer on the host's filesystem and prints the mountpoint.</p>
 <h2>OPTIONS</h2>
<p><b>-l | --label</b> <i>label</i></p>

<p>Specify an SELinux context for the mounted layer.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage mount my-container
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-mounted(1) containers-storage-unmount(1)</p>
