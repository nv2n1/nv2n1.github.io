---
title: "containers-storage-get-image-data(1)"
name: "containers-storage-get-image-data"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-get-image-data/"
description: "containers-storage-get-image-data – Retrieve lookaside data for an image"
---

<p>containers-storage-get-image-data – Retrieve lookaside data for an image</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage get-image-data [options [...]] imageNameOrID dataName</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves a piece of named data which is associated with an image.</p>
 <h2>OPTIONS</h2>
<p><b>-f | --file</b> <i>file</i></p>

<p>Write the data to a file instead of stdout.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage get-image-data -f manifest.json my-image manifest
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-list-image-data(1) containers-storage-get-image-data-size(1) containers-storage-get-image-data-digest(1) containers-storage-set-image-data(1)</p>
