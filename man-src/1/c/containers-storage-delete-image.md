---
title: "containers-storage-delete-image(1)"
name: "containers-storage-delete-image"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-delete-image/"
description: "containers-storage-delete-image – Delete an image"
---

<p>containers-storage-delete-image – Delete an image</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage delete-image imageNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>Deletes an image if it is not currently being used by any containers. If the image's top layer is not being used by any other images, it will be removed. If that image's parent is then not being used by other images, it, too, will be removed, and this will be repeated for each parent's parent.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage delete-image my-base-image
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-create-image(1) containers-storage-delete-container(1) containers-storage-delete-layer(1)</p>
