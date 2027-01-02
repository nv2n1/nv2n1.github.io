---
title: "containers-storage-applydiff-using-staging-dir(1)"
name: "containers-storage-applydiff-using-staging-dir"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-applydiff-using-staging-dir/"
description: "containers-storage-applydiff-using-staging-dir – Apply a layer diff to a layer using a staging directory"
---

<p>containers-storage-applydiff-using-staging-dir – Apply a layer diff to a layer using a staging directory</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage applydiff-using-staging-dir layerNameOrID source</code></pre><h2>DESCRIPTION</h2>
<p>When a layer is first created, it contains no changes relative to its parent layer. The layer can either be mounted read-write and its contents modified directly, or contents can be added (or removed) by applying a layer diff. A layer diff takes the form of a (possibly compressed) tar archive with additional information present in its headers, and can be produced by running <i>containers-storage diff</i> or an equivalent.</p>

<p>Differently than <b>apply-diff</b>, the command <b>applydiff-using-staging-dir</b> first creates a staging directory and then moves the final result to the destination.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage applydiff-using-staging-dir 5891b5b522 /path/to/diff
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-apply-diff(1) containers-storage-changes(1) containers-storage-diff(1) containers-storage-diffsize(1)</p>
