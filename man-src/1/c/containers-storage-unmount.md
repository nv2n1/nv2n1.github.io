---
title: "containers-storage-unmount(1)"
name: "containers-storage-unmount"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-unmount/"
description: "containers-storage-unmount – Unmount a layer or a container's layer"
---

<p>containers-storage-unmount – Unmount a layer or a container's layer</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage unmount layerOrContainerMountpointOrNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>Unmounts a layer or a container's layer from the host's filesystem.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage unmount my-container
containers-storage unmount /var/lib/containers/storage/mounts/my-container
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-mount(1) containers-storage-mounted(1)</p>
