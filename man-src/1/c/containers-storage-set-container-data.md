---
title: "containers-storage-set-container-data(1)"
name: "containers-storage-set-container-data"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-set-container-data/"
description: "containers-storage-set-container-data – Set lookaside data for a container"
---

<p>containers-storage-set-container-data – Set lookaside data for a container</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage set-container-data [options [...]] containerNameOrID dataName</code></pre><h2>DESCRIPTION</h2>
<p>Sets a piece of named data which is associated with a container.</p>
 <h2>OPTIONS</h2>
<p><b>-f | --file</b> <i>filename</i></p>

<p>Read the data contents from a file instead of stdin.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage set-container-data -f ./config.json my-container configuration
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-list-container-data(1) containers-storage-get-container-data(1) containers-storage-get-container-data-size(1) containers-storage-get-container-data-digest(1)</p>
