---
title: "containers-storage-set-image-data(1)"
name: "containers-storage-set-image-data"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-set-image-data/"
description: "containers-storage-set-image-data – Set lookaside data for an image"
---

<p>containers-storage-set-image-data – Set lookaside data for an image</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage set-image-data [options [...]] imageNameOrID dataName</code></pre><h2>DESCRIPTION</h2>
<p>Sets a piece of named data which is associated with an image.</p>
 <h2>OPTIONS</h2>
<p><b>-f | --file</b> <i>filename</i></p>

<p>Read the data contents from a file instead of stdin.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage set-image-data -f ./manifest.json my-image manifest
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-list-image-data(1) containers-storage-get-image-data(1) containers-storage-get-image-data-size(1) containers-storage-get-image-data-digest(1)</p>
