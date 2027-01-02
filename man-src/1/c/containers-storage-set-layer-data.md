---
title: "containers-storage-set-layer-data(1)"
name: "containers-storage-set-layer-data"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-set-layer-data/"
description: "containers-storage-set-layer-data – Set lookaside data for a layer"
---

<p>containers-storage-set-layer-data – Set lookaside data for a layer</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage set-layer-data [options [...]] layerID dataName</code></pre><h2>DESCRIPTION</h2>
<p>Sets a piece of named data which is associated with a layer.</p>
 <h2>OPTIONS</h2>
<p><b>-f | --file</b> <i>filename</i></p>

<p>Read the data contents from a file instead of stdin.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage set-layer-data \
 -f ./config.json \
 2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824 \
 configuration
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-get-layer-data(1)</p>
