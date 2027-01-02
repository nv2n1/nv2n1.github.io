---
title: "containers-storage-create-container(1)"
name: "containers-storage-create-container"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-create-container/"
description: "containers-storage-create-container – Create a container"
---

<p>containers-storage-create-container – Create a container</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage create-container [options...] imageNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>Creates a container, using the specified image as the starting point for its root filesystem.</p>
 <h2>OPTIONS</h2>
<p><b>-n | --name</b> <i>name</i></p>

<p>Sets an optional name for the container. If a name is already in use, an error is returned.</p>

<p><b>-i | --id</b> <i>ID</i></p>

<p>Sets the ID for the container. If none is specified, one is generated.</p>

<p><b>-m | --metadata</b> <i>metadata-value</i></p>

<p>Sets the metadata for the container to the specified value.</p>

<p><b>-f | --metadata-file</b> <i>metadata-file</i></p>

<p>Sets the metadata for the container to the contents of the specified file.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage create-container -f manifest.json -n new-container goodimage
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-create-image(1) containers-storage-create-layer(1) containers-storage-delete-container(1)</p>
