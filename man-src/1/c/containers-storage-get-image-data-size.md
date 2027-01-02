---
title: "containers-storage-get-image-data-size(1)"
name: "containers-storage-get-image-data-size"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-get-image-data-size/"
description: "containers-storage-get-image-data-size – Retrieve the size of a lookaside data item"
---

<p>containers-storage-get-image-data-size – Retrieve the size of a lookaside data item</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage get-image-data-size imageNameOrID dataName</code></pre><h2>DESCRIPTION</h2>
<p>Prints the size of the named data item which is associated with the specified image.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage get-image-data-size my-image manifest.json
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-get-image-data(1) containers-storage-get-image-data-digest(1) containers-storage-list-image-data(1) containers-storage-set-image-data(1)</p>
