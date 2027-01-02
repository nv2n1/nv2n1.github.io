---
title: "containers-storage-layer(1)"
name: "containers-storage-layer"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-layer/"
description: "containers-storage-layer – Examine a single layer"
---

<p>containers-storage-layer – Examine a single layer</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage layer layerNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve information about a layer: its ID, any names it has, and the ID of its parent, if it has one.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage layer 49bff34e4baf9378c01733d02276a731a4c4771ebeab305020c5303679f88bb8
containers-storage layer my-favorite-layer
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-image(1) containers-storage-container(1)</p>
