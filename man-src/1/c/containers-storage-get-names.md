---
title: "containers-storage-get-names(1)"
name: "containers-storage-get-names"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-get-names/"
description: "containers-storage-get-names – Get names of a layer/image/container"
---

<p>containers-storage-get-names – Get names of a layer/image/container</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage get-names layerOrImageOrContainerNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>In addition to IDs, <i>layers</i>, <i>images</i>, and <i>containers</i> can have human-readable names assigned to them in <i>containers-storage</i>. The <i>get-names</i> command can be used to read the list of names for any of them.</p>
  <h2>EXAMPLE</h2>
<pre>containers-storage get-names \
 f3be6c6134d0d980936b4c894f1613b69a62b79588fdeda744d0be3693bde8ec
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-add-names(1) containers-storage-remove-names(1) containers-storage-set-names(1)</p>
