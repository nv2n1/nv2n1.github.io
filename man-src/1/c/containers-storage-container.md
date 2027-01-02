---
title: "containers-storage-container(1)"
name: "containers-storage-container"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-container/"
description: "containers-storage-container – Examine a single container"
---

<p>containers-storage-container – Examine a single container</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage container containerNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve information about a container: any names it has, which image was used to create it, any names that image has, and the ID of the container's layer.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage container f3be6c6134d0d980936b4c894f1613b69a62b79588fdeda744d0be3693bde8ec
containers-storage container my-awesome-container
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-containers(1) containers-storage-image(1) containers-storage-layer(1)</p>
