---
title: "containers-storage-image(1)"
name: "containers-storage-image"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-image/"
description: "containers-storage-image – Examine a single image"
---

<p>containers-storage-image – Examine a single image</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage image imageNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve information about an image: its ID, any names it has, and the ID of its top layer.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage image 49bff34e4baf9378c01733d02276a731a4c4771ebeab305020c5303679f88bb8
containers-storage image my-favorite-image
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-images(1) containers-storage-layer(1) containers-storage-container(1)</p>
