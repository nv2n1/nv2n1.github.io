---
title: "containers-storage-diff(1)"
name: "containers-storage-diff"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-diff/"
description: "containers-storage-diff – Generate a layer diff"
---

<p>containers-storage-diff – Generate a layer diff</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage diff [options [...]] layerNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>Generates a layer diff representing the changes made in the specified layer. If the layer was populated using a layer diff, the result aims to be bit-for-bit identical with the one that was applied, including the type of compression which was applied.</p>
 <h2>OPTIONS</h2>
<p><b>-f | --file</b> <i>file</i></p>

<p>Write the diff to the specified file instead of stdout.</p>

<p><b>-c | --gzip</b></p>

<p>Force the diff to be compressed using gzip compression. If the layer was populated by a layer diff, and that layer diff was compressed, this will be done automatically.</p>

<p><b>-u | --uncompressed</b></p>

<p>Force the diff to be uncompressed. If the layer was populated by a layer diff, and that layer diff was compressed, it will be decompressed for output.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage diff my-base-layer
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-applydiff(1) containers-storage-changes(1) containers-storage-diffsize(1)</p>
