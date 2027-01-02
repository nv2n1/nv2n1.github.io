---
title: "containers-storage-copy(1)"
name: "containers-storage-copy"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-copy/"
description: "containers-storage-copy – Copy content into a layer"
---

<p>containers-storage-copy – Copy content into a layer</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage copy [--chown UID[:GID]] [sourceLayerNameOrID:]/path [...] targetLayerNameOrID:/path</code></pre><h2>DESCRIPTION</h2>
<p>Copies contents from a layer, or outside of layers, into a layer, performing ID mapping as appropriate.</p>
 <h2>OPTIONS</h2>
<p><b>--chown</b> <i>UID[:GID]</i></p>

<p>Set owners for the new copies to the specified UID/GID pair. If the GID is not specified, the UID is used. The owner IDs are mapped as appropriate for the target layer.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage copy layer-with-mapping:/root/config.txt layer-with-different-mapping:/root/config.txt
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage(1)</p>
