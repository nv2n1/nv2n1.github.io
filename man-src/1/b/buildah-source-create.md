---
title: "buildah-source-create(1)"
name: "buildah-source-create"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-source-create/"
description: "buildah-source-create – Create and initialize a source image"
---

<p>buildah-source-create – Create and initialize a source image</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah source create [options] path</code></pre><h2>DESCRIPTION</h2>
<p>Create and initialize a source image. A source image is an OCI artifact; an OCI image with a custom config media type.</p>

<p>Note that the buildah-source command and all its subcommands are experimental and may be subject to future changes</p>
 <h2>OPTIONS</h2>
<p><b>--author</b> <i>author</i></p>

<p>Set the author of the source image mentioned in the config. By default, no author is set.</p>

<p><b>--time-stamp</b> <i>bool-value</i></p>

<p>Set the created time stamp in the image config. By default, the time stamp is set.</p>
