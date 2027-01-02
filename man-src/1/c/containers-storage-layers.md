---
title: "containers-storage-layers(1)"
name: "containers-storage-layers"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-layers/"
description: "containers-storage-layers – List known layers"
---

<p>containers-storage-layers – List known layers</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage [options [...]] layers</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves information about all known layers and lists their IDs and names, the IDs and names of any images which list those layers as their top layer, and the IDs and names of any containers for which the layer serves as the container's own layer.</p>
 <h2>OPTIONS</h2>
<p><b>-t | --tree</b></p>

<p>Display results using a tree to show the hierarchy of parent-child relationships between layers.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage layers
containers-storage layers -t
</pre>
