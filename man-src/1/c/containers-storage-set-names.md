---
title: "containers-storage-set-names(1)"
name: "containers-storage-set-names"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-set-names/"
description: "containers-storage-set-names – Set names for a layer/image/container"
---

<p>containers-storage-set-names – Set names for a layer/image/container</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage set-names [-n name [...]] layerOrImageOrContainerNameOrID</code></pre><h2>DESCRIPTION</h2>
<p>In addition to IDs, <i>layers</i>, <i>images</i>, and <i>containers</i> can have human-readable names assigned to them in <i>containers-storage</i>. The <i>set-names</i> command can be used to reset the list of names for any of them.</p>
 <h2>OPTIONS</h2>
<p><b>-n | --name</b> <i>name</i></p>

<p>Specifies a name to set on the layer, image, or container. If a specified name is already used by another layer, image, or container, it is removed from that other layer, image, or container. Any names which are currently assigned to this layer, image, or container, and which are not specified using this option, will be removed from the layer, image, or container.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage set-names \
 -n my-one-and-only-name \
 f3be6c6134d0d980936b4c894f1613b69a62b79588fdeda744d0be3693bde8ec
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-add-names(1) containers-storage-get-names(1) containers-storage-remove-names(1)</p>
