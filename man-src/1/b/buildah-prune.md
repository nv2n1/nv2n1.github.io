---
title: "buildah-prune(1)"
name: "buildah-prune"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-prune/"
description: "buildah-prune – Cleanup intermediate images as well as build and mount cache."
---

<p>buildah-prune – Cleanup intermediate images as well as build and mount cache.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah prune</code></pre><h2>DESCRIPTION</h2>
<p>Cleanup intermediate images as well as build and mount cache.</p>
 <h2>OPTIONS</h2>
<p><b>--all</b>, <b>-a</b></p>

<p>All local images will be removed from the system that do not have containers using the image as a reference image.</p>

<p><b>--force</b>, <b>-f</b></p>

<p>This option will cause Buildah to remove all containers that are using the image before removing the image from the system.</p>
 <h2>EXAMPLE</h2>
<p>buildah prune</p>

<p>buildah prune --force</p>
 <h2>SEE ALSO</h2>
<p>buildah(1), <a href="/docs/linux/man/5-containers-registries-conf/">containers-registries.conf</a>(5), containers-storage.conf(5)</p>
