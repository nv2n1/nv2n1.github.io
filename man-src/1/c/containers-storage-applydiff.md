---
title: "containers-storage-applydiff(1)"
name: "containers-storage-applydiff"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-applydiff/"
description: "containers-storage-apply-diff – Apply a layer diff to a layer"
---

<p>containers-storage-apply-diff – Apply a layer diff to a layer</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage apply-diff [options [...]] layerNameOrID [referenceLayerNameOrID]</code></pre><h2>DESCRIPTION</h2>
<p>When a layer is first created, it contains no changes relative to its parent layer. The layer can either be mounted read-write and its contents modified directly, or contents can be added (or removed) by applying a layer diff. A layer diff takes the form of a (possibly compressed) tar archive with additional information present in its headers, and can be produced by running <i>containers-storage diff</i> or an equivalent.</p>

<p>Layer diffs are not typically applied manually. More often they are applied by a tool which is being used to import an entire image, such as <b>skopeo</b>.</p>
 <h2>OPTIONS</h2>
<p><b>-f | --file</b> <i>filename</i></p>

<p>Specifies the name of a file from which the diff should be read. If this option is not used, the diff is read from standard input.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage apply-diff -f 71841c97e320d6cde.tar.gz layer1
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-changes(1) containers-storage-diff(1) containers-storage-diffsize(1)</p>
