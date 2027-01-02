---
title: "containers-storage-create-layer(1)"
name: "containers-storage-create-layer"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-create-layer/"
description: "containers-storage-create-layer – Create a layer"
---

<p>containers-storage-create-layer – Create a layer</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage create-layer [options [...]] [parentLayerNameOrID]</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new layer which either has a specified layer as its parent, or if no parent is specified, is empty.</p>
 <h2>OPTIONS</h2>
<p><b>-n</b> <i>name</i></p>

<p>Sets an optional name for the layer. If a name is already in use, an error is returned.</p>

<p><b>-i | --id</b> <i>ID</i></p>

<p>Sets the ID for the layer. If none is specified, one is generated.</p>

<p><b>-l | --label</b> <i>mount-label</i></p>

<p>Sets the label which should be assigned as an SELinux context when mounting the layer.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage create-layer -f manifest.json -n new-layer somelayer
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-create-container(1) containers-storage-create-image(1) containers-storage-delete-layer(1)</p>
