---
title: "containers-storage-get-container-data(1)"
name: "containers-storage-get-container-data"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-get-container-data/"
description: "containers-storage-get-container-data – Retrieve lookaside data for a container"
---

<p>containers-storage-get-container-data – Retrieve lookaside data for a container</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage get-container-data [options [...]] containerNameOrID dataName</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves a piece of named data which is associated with a container.</p>
 <h2>OPTIONS</h2>
<p><b>-f | --file</b> <i>file</i></p>

<p>Write the data to a file instead of stdout.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage get-container-data -f config.json my-container configuration
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-list-container-data(1) containers-storage-get-container-data-size(1) containers-storage-get-container-data-digest(1) containers-storage-set-container-data(1)</p>
