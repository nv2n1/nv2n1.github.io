---
title: "buildah-manifest-annotate(1)"
name: "buildah-manifest-annotate"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-manifest-annotate/"
description: "buildah-manifest-annotate – Add and update information about an image or artifact to a manifest list or image index."
---

<p>buildah-manifest-annotate – Add and update information about an image or artifact to a manifest list or image index.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah manifest annotate [options...] listNameOrIndexName imageManifestDigestOrImageOrArtifactName</code></pre><h2>DESCRIPTION</h2>
<p>Adds or updates information about an image or artifact included in a manifest list or image index.</p>
 <h2>RETURN VALUE</h2>
<p>The list image's ID and the digest of the image's manifest.</p>
 <h2>OPTIONS</h2>
<p><b>--annotation</b> <i>annotation=value</i></p>

<p>Set an annotation on the entry for the specified image or artifact. If <b>--index</b> is also specified, sets the annotation on the entire image index.</p>

<p><b>--arch</b></p>

<p>Override the architecture which the list or index records as a requirement for the image. This is usually automatically retrieved from the image's configuration information, so it is rarely necessary to use this option.</p>

<p><b>--features</b></p>

<p>Specify the features list which the list or index records as requirements for the image. This option is rarely used.</p>

<p><b>--index</b></p>

<p>Treats arguments to the <b>--annotation</b> option as annotation values to be set on the image index itself rather than on an entry in the image index. Implied for <b>--subject</b>.</p>

<p><b>--os</b></p>

<p>Override the OS which the list or index records as a requirement for the image. This is usually automatically retrieved from the image's configuration information, so it is rarely necessary to use this option.</p>

<p><b>--os-features</b></p>

<p>Specify the OS features list which the list or index records as requirements for the image. This option is rarely used.</p>

<p><b>--os-version</b></p>

<p>Specify the OS version which the list or index records as a requirement for the image. This option is rarely used.</p>

<p><b>--subject</b> <i>imageName</i></p>

<p>Set the <i>subject</i> field in the image index to mark the image index as being associated with the specified image in some way. An image index can only be associated with, at most, one subject.</p>

<p><b>--variant</b></p>

<p>Specify the variant which the list or index records for the image. This option is typically used to distinguish between multiple entries which share the same architecture value, but which expect different versions of its instruction set.</p>
 <h2>EXAMPLE</h2>
<pre>buildah manifest annotate --arch arm64 --variant v8 mylist:v1.11 sha256:c829b1810d2dbb456e74a695fd3847530c8319e5a95dca623e9f1b1b89020d8b
506d8f4bb54931ea03a7e70173a0ed6302e3fb92dfadb3955ba5c17812e95c51: sha256:c829b1810d2dbb456e74a695fd3847530c8319e5a95dca623e9f1b1b89020d8b
</pre>

<pre>buildah manifest annotate --index --annotation food=yummy mylist:v1.11
506d8f4bb54931ea03a7e70173a0ed6302e3fb92dfadb3955ba5c17812e95c51: sha256:c829b1810d2dbb456e74a695fd3847530c8319e5a95dca623e9f1b1b89020d8b
</pre>
 <h2>SEE ALSO</h2>
<p>buildah(1), buildah-manifest(1), buildah-manifest-create(1), buildah-manifest-add(1), buildah-manifest-remove(1), buildah-manifest-inspect(1), buildah-manifest-push(1), buildah-rmi(1)</p>
