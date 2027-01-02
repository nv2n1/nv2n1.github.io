---
title: "containers-storage-create-image(1)"
name: "containers-storage-create-image"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-create-image/"
description: "containers-storage-create-image – Create an image"
---

<p>containers-storage-create-image – Create an image</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage create-image [options...] topLayerNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>Creates an image, referring to the specified layer as the one which should be used as the basis for containers which will be based on the image.</p>
 <h2>OPTIONS</h2>
<p><b>-n | --name</b> <i>name</i></p>

<p>Sets an optional name for the image. If a name is already in use, an error is returned.</p>

<p><b>-i | --id</b> <i>ID</i></p>

<p>Sets the ID for the image. If none is specified, one is generated.</p>

<p><b>-m | --metadata</b> <i>metadata-value</i></p>

<p>Sets the metadata for the image to the specified value.</p>

<p><b>-f | --metadata-file</b> <i>metadata-file</i></p>

<p>Sets the metadata for the image to the contents of the specified file.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage create-image -f manifest.json -n new-image somelayer
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-create-container(1) containers-storage-create-layer(1) containers-storage-delete-image(1)</p>
