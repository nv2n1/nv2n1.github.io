---
title: "containers-storage-get-container-run-dir(1)"
name: "containers-storage-get-container-run-dir"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-get-container-run-dir/"
description: "containers-storage-get-container-run-dir – Find runtime lookaside directory for a container"
---

<p>containers-storage-get-container-run-dir – Find runtime lookaside directory for a container</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage get-container-run-dir [options [...]] containerNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>Prints the location of a directory which the caller can use to store lookaside information which should be cleaned up when the host is rebooted.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage get-container-run-dir my-container
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-get-container-dir(1)</p>
