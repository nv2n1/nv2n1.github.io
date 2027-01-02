---
title: "containers-storage-dedup(1)"
name: "containers-storage-dedup"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-dedup/"
description: "containers-storage-dedup – Deduplicate similar files in the images"
---

<p>containers-storage-dedup – Deduplicate similar files in the images</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage dedup</code></pre><h2>DESCRIPTION</h2>
<p>Find similar files in the images and deduplicate them. It requires reflink support from the file system.</p>
 <h2>OPTIONS</h2>
<p><b>--hash-method</b> <i>method</i></p>

<p>Specify the function to use to calculate the hash for a file. It can be one of: <i>size</i>, <i>crc</i>, <i>sha256sum</i>.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage dedup
</pre>
