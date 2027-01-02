---
title: "containers-storage-get-container-data-digest(1)"
name: "containers-storage-get-container-data-digest"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-get-container-data-digest/"
description: "containers-storage-get-container-data-digest – Retrieve the digest of a lookaside data item"
---

<p>containers-storage-get-container-data-digest – Retrieve the digest of a lookaside data item</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage get-container-data-digest containerNameOrID dataName</code></pre><h2>DESCRIPTION</h2>
<p>Prints the digest of the named data item which is associated with the specified container.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage get-container-data-digest my-container manifest.json
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-get-container-data(1) containers-storage-get-container-data-size(1) containers-storage-list-container-data(1) containers-storage-set-container-data(1)</p>
