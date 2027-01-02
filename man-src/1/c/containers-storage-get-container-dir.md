---
title: "containers-storage-get-container-dir(1)"
name: "containers-storage-get-container-dir"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-get-container-dir/"
description: "containers-storage-get-container-dir – Find lookaside directory for a container"
---

<p>containers-storage-get-container-dir – Find lookaside directory for a container</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage get-container-dir [options [...]] containerNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>Prints the location of a directory which the caller can use to store lookaside information which should be cleaned up when the container is deleted.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage get-container-dir my-container
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-get-container-run-dir(1)</p>
