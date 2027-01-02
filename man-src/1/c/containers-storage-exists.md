---
title: "containers-storage-exists(1)"
name: "containers-storage-exists"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-exists/"
description: "containers-storage-exists – Check if a layer, image, or container exists"
---

<p>containers-storage-exists – Check if a layer, image, or container exists</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage exists [options [...]] layerOrImageOrContainerNameOrID [...]</code></pre><h2>DESCRIPTION</h2>
<p>Checks if there are layers, images, or containers which have the specified names or IDs.</p>
 <h2>OPTIONS</h2>
<p><b>-c | --container</b></p>

<p>Only succeed if the names or IDs are that of containers.</p>

<p><b>-i | --image</b></p>

<p>Only succeed if the names or IDs are that of images.</p>

<p><b>-l | --layer</b></p>

<p>Only succeed if the names or IDs are that of layers.</p>

<p><b>-q | --quiet</b></p>

<p>Suppress output.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage exists my-base-layer
</pre>
