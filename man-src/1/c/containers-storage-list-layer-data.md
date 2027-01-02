---
title: "containers-storage-list-layer-data(1)"
name: "containers-storage-list-layer-data"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-list-layer-data/"
description: "containers-storage-list-layer-data – List lookaside data for a layer"
---

<p>containers-storage-list-layer-data – List lookaside data for a layer</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage list-layer-data layerID</code></pre><h2>DESCRIPTION</h2>
<p>List the pieces of named data which are associated with a layer.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage list-layer-data 2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-get-layer-data(1) containers-storage-get-layer-data-digest(1) containers-storage-set-layer-data(1)</p>
