---
title: "buildah-inspect(1)"
name: "buildah-inspect"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-inspect/"
description: "buildah-inspect – Display information about working containers or images or manifest lists."
---

<p>buildah-inspect – Display information about working containers or images or manifest lists.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah inspect [options] [--] object</code></pre><h2>DESCRIPTION</h2>
<p>Prints the low-level information on Buildah object(s) (e.g. container, images, manifest lists) identified by name or ID. By default, this will render all results in a JSON array. If the container, image, or manifest lists have the same name, this will return container JSON for an unspecified type. If a format is specified, the given template will be executed for each result.</p>
 <h2>OPTIONS</h2>
<p><b>--format</b>, <b>-f</b> <i>template</i></p>

<p>Use <i>template</i> as a Go template when formatting the output.</p>

<p>Users of this option should be familiar with the ⟨https://golang.org/pkg/text/template/⟩ in the Go standard library, and of internals of Buildah's implementation.</p>

<p><b>--type</b>, <b>-t</b> <b>container</b> | <b>image</b> | <b>manifest</b></p>

<p>Specify whether <i>object</i> is a container, image or a manifest list.</p>
 <h2>EXAMPLE</h2>
<p>buildah inspect containerID</p>

<p>buildah inspect --type container containerID</p>

<p>buildah inspect --type image imageID</p>

<p>buildah inspect --format '{{.OCIv1.Config.Env}}' alpine</p>
 <h2>SEE ALSO</h2>
<p>buildah(1)</p>
