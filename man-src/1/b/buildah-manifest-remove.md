---
title: "buildah-manifest-remove(1)"
name: "buildah-manifest-remove"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-manifest-remove/"
description: "buildah-manifest-remove – Remove an image from a manifest list or image index."
---

<p>buildah-manifest-remove – Remove an image from a manifest list or image index.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah manifest remove listNameOrIndexName imageNameOrManifestDigestOrArtifactName</code></pre><h2>DESCRIPTION</h2>
<p>Removes the image with the specified name or digest from the specified manifest list or image index, or the specified artifact from the specified image index.</p>
 <h2>RETURN VALUE</h2>
<p>The list image's ID and the digest of the removed image's manifest.</p>
 <h2>EXAMPLE</h2>
<pre>buildah manifest remove mylist:v1.11 sha256:f81f09918379d5442d20dff82a298f29698197035e737f76e511d5af422cabd7
506d8f4bb54931ea03a7e70173a0ed6302e3fb92dfadb3955ba5c17812e95c51: sha256:f81f09918379d5442d20dff82a298f29698197035e737f76e511d5af422cabd7
</pre>
 <h2>SEE ALSO</h2>
<p>buildah(1), buildah-manifest(1), buildah-manifest-create(1), buildah-manifest-add(1), buildah-manifest-annotate(1), buildah-manifest-inspect(1), buildah-manifest-push(1), buildah-rmi(1)</p>
