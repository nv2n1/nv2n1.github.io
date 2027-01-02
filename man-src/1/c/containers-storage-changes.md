---
title: "containers-storage-changes(1)"
name: "containers-storage-changes"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-changes/"
description: "containers-storage-changes – Produce a list of changes in a layer"
---

<p>containers-storage-changes – Produce a list of changes in a layer</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage changes layerNameOrID [referenceLayerNameOrID]</code></pre><h2>DESCRIPTION</h2>
<p>When a layer is first created, it contains no changes relative to its parent layer. After that is changed, the <i>containers-storage changes</i> command can be used to obtain a summary of which files have been added, deleted, or modified in the layer.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage changes f3be6c6134d0d980936b4c894f1613b69a62b79588fdeda744d0be3693bde8ec
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-applydiff(1) containers-storage-diff(1) containers-storage-diffsize(1)</p>
