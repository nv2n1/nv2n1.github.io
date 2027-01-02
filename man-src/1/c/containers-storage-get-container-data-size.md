---
title: "containers-storage-get-container-data-size(1)"
name: "containers-storage-get-container-data-size"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-get-container-data-size/"
description: "containers-storage-get-container-data-size – Retrieve the size of a lookaside data item"
---

<p>containers-storage-get-container-data-size – Retrieve the size of a lookaside data item</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage get-container-data-size containerNameOrID dataName</code></pre><h2>DESCRIPTION</h2>
<p>Prints the size of the named data item which is associated with the specified container.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage get-container-data-size my-container blah.foo
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-get-container-data(1) containers-storage-get-container-data-digest(1) containers-storage-list-container-data(1) containers-storage-set-image-data(1)</p>
