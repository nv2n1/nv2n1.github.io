---
title: "containers-storage-delete-layer(1)"
name: "containers-storage-delete-layer"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-delete-layer/"
description: "containers-storage-delete-layer – Delete a layer"
---

<p>containers-storage-delete-layer – Delete a layer</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage delete-layer layerNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>Deletes a layer if it is not currently being used by any images or containers, and is not the parent of any other layers.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage delete-layer my-base-layer
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-create-layer(1) containers-storage-delete-image(1) containers-storage-delete-layer(1)</p>
