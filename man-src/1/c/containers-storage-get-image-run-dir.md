---
title: "containers-storage-get-image-run-dir(1)"
name: "containers-storage-get-image-run-dir"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-get-image-run-dir/"
description: "containers-storage-get-image-run-dir – Find runtime lookaside directory for an image"
---

<p>containers-storage-get-image-run-dir – Find runtime lookaside directory for an image</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage get-image-run-dir [options [...]] imageNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>Prints the location of a directory which the caller can use to store lookaside information which should be cleaned up when the host is rebooted.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage get-image-run-dir my-image
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-get-image-dir(1)</p>
