---
title: "containers-storage-remove-names(1)"
name: "containers-storage-remove-names"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-remove-names/"
description: "containers-storage-remove-names – Remove names from a layer/image/container"
---

<p>containers-storage-remove-names – Remove names from a layer/image/container</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage remove-names [options [...]] layerOrImageOrContainerNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>In addition to IDs, <i>layers</i>, <i>images</i>, and <i>containers</i> can have human-readable names assigned to them in <i>containers-storage</i>. The <i>remove-names</i> command can be used to remove one or more names from them.</p>
 <h2>OPTIONS</h2>
<p><b>-n | --name</b> <i>name</i></p>

<p>Specifies a name to remove from the layer, image, or container.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage remove-names -n my-for-realsies-awesome-container f3be6c6134d0d980936b4c894f1613b69a62b79588fdeda744d0be3693bde8ec
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-add-names(1) containers-storage-get-names(1) containers-storage-set-names(1)</p>
