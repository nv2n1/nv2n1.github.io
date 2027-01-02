---
title: "containers-storage-gc(1)"
name: "containers-storage-gc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-gc/"
description: "containers-storage-gc – Garbage collect leftovers from partial layers/images/containers"
---

<p>containers-storage-gc – Garbage collect leftovers from partial layers/images/containers</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage gc</code></pre><h2>DESCRIPTION</h2>
<p>Removes additional data for layers, images, and containers which would correspond to layers, images, and containers which don't actually exist, but which may have been left on the filesystem after canceled attempts to create those layers, images, or containers.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage gc
</pre>
