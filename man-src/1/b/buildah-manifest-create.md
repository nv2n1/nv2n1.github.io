---
title: "buildah-manifest-create(1)"
name: "buildah-manifest-create"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-manifest-create/"
description: "buildah-manifest-create – Create a manifest list or image index."
---

<p>buildah-manifest-create – Create a manifest list or image index.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah manifest create [options...] listNameOrIndexName [imageName ...]</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new manifest list and stores it as an image in local storage using the specified name.</p>

<p>If additional images are specified, they are added to the newly-created list or index.</p>
 <h2>RETURN VALUE</h2>
<p>The randomly-generated image ID of the newly-created list or index. The image can be deleted using the <i>buildah rmi</i> command.</p>
 <h2>OPTIONS</h2>
<p><b>--all</b></p>

<p>If any of the images which should be added to the new list or index are themselves lists or indexes, add all of their contents. By default, only one image from such a list will be added to the newly-created list or index.</p>

<p><b>--amend</b></p>

<p>If a manifest list named <i>listNameOrIndexName</i> already exists, modify the preexisting list instead of exiting with an error. The contents of <i>listNameOrIndexName</i> are not modified if no *imageName*s are given.</p>

<p><b>--annotation</b> <i>annotation=value</i></p>

<p>Set an annotation on the newly-created image index.</p>

<p><b>--tls-verify</b> <i>bool-value</i></p>

<p>Require HTTPS and verification of certificates when talking to container registries (defaults to true). TLS verification cannot be used when talking to an insecure registry.</p>
 <h2>EXAMPLE</h2>
<pre>buildah manifest create mylist:v1.11
941c1259e4b85bebf23580a044e4838aa3c1e627528422c9bf9262ff1661fca9
buildah manifest create --amend mylist:v1.11
941c1259e4b85bebf23580a044e4838aa3c1e627528422c9bf9262ff1661fca9
</pre>

<pre>buildah manifest create mylist:v1.11 docker://fedora
941c1259e4b85bebf23580a044e4838aa3c1e627528422c9bf9262ff1661fca9
</pre>

<pre>buildah manifest create --all mylist:v1.11 docker://fedora
941c1259e4b85bebf23580a044e4838aa3c1e627528422c9bf9262ff1661fca9
</pre>
 <h2>SEE ALSO</h2>
<p>buildah(1), buildah-manifest(1), buildah-manifest-add(1), buildah-manifest-remove(1), buildah-manifest-annotate(1), buildah-manifest-inspect(1), buildah-manifest-push(1), buildah-rmi(1)</p>
