---
title: "containers-storage-create-storage-layer(1)"
name: "containers-storage-create-storage-layer"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-create-storage-layer/"
description: "containers-storage-create-storage-layer – Create a layer in a lower-level storage driver"
---

<p>containers-storage-create-storage-layer – Create a layer in a lower-level storage driver</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage create-storage-layer [options [...]] [parentLayerNameOrID]</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new layer using the lower-level storage driver which either has a specified layer as its parent, or if no parent is specified, is empty.</p>
 <h2>OPTIONS</h2>
<p><b>-i | --id</b> <i>ID</i></p>

<p>Sets the ID for the layer. If none is specified, one is generated.</p>

<p><b>-l | --label</b> <i>mount-label</i></p>

<p>Sets the label which should be assigned as an SELinux context when mounting the layer.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage create-storage-layer somelayer
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-create-container(1) containers-storage-create-image(1) containers-storage-delete-layer(1)</p>
