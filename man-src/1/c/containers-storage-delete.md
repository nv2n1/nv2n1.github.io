---
title: "containers-storage-delete(1)"
name: "containers-storage-delete"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-delete/"
description: "containers-storage-delete – Force deletion of a layer, image, or container"
---

<p>containers-storage-delete – Force deletion of a layer, image, or container</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage delete layerOrImageOrContainerNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>Deletes a specified layer, image, or container, with no safety checking. This can corrupt data, and may be removed.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage delete my-base-layer
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-delete-container(1) containers-storage-delete-image(1) containers-storage-delete-layer(1)</p>
