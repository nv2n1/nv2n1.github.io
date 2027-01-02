---
title: "containers-storage-set-metadata(1)"
name: "containers-storage-set-metadata"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-set-metadata/"
description: "containers-storage-set-metadata – Set metadata for a layer, image, or container"
---

<p>containers-storage-set-metadata – Set metadata for a layer, image, or container</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage set-metadata [options [...]] layerOrImageOrContainerNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>Updates the metadata associated with a layer, image, or container. Metadata is intended to be small, and is expected to be cached in memory.</p>
 <h2>OPTIONS</h2>
<p><b>-f | --metadata-file</b> <i>filename</i></p>

<p>Use the contents of the specified file as the metadata.</p>

<p><b>-m | --metadata</b> <i>value</i></p>

<p>Use the specified value as the metadata.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage set-metadata -m &quot;compression: gzip&quot; my-layer
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-metadata(1)</p>
