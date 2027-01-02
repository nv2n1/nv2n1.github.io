---
title: "containers-storage-metadata(1)"
name: "containers-storage-metadata"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-metadata/"
description: "containers-storage-metadata – Retrieve metadata for a layer, image, or container"
---

<p>containers-storage-metadata – Retrieve metadata for a layer, image, or container</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage metadata [options [...]] layerOrImageOrContainerNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>Outputs metadata associated with a layer, image, or container. Metadata is intended to be small, and is expected to be cached in memory.</p>
 <h2>OPTIONS</h2>
<p><b>-q | --quiet</b></p>

<p>Don't print the ID or name of the item with which the metadata is associated.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage metadata -q my-image &gt; my-image.txt
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-set-metadata(1)</p>
