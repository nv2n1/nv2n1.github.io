---
title: "containers-storage-diffsize(1)"
name: "containers-storage-diffsize"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-diffsize/"
description: "containers-storage-diffsize – Compute the size of a layer diff"
---

<p>containers-storage-diffsize – Compute the size of a layer diff</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage diffsize layerNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>Computes the expected size of the layer diff which would be generated for the specified layer.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage diffsize my-base-layer
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-applydiff(1) containers-storage-changes(1) containers-storage-diff(1)</p>
