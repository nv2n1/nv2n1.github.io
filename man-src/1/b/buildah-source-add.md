---
title: "buildah-source-add(1)"
name: "buildah-source-add"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-source-add/"
description: "buildah-source-add – Add a source artifact to a source image"
---

<p>buildah-source-add – Add a source artifact to a source image</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah source add [options] path artifact</code></pre><h2>DESCRIPTION</h2>
<p>Add add a source artifact to a source image. The artifact will be added as a gzip-compressed tar ball. Add attempts to auto-tar and auto-compress only if necessary.</p>

<p>Note that the buildah-source command and all its subcommands are experimental and may be subject to future changes</p>
 <h2>OPTIONS</h2>
<p><b>--annotation</b> <i>key=value</i></p>

<p>Add an annotation to the layer descriptor in the source-image manifest. The input format is <b>key=value</b>.</p>
