---
title: "buildah-manifest-inspect(1)"
name: "buildah-manifest-inspect"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-manifest-inspect/"
description: "buildah-manifest-inspect – Display a manifest list or image index."
---

<p>buildah-manifest-inspect – Display a manifest list or image index.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah manifest inspect listNameOrIndexName</code></pre><h2>DESCRIPTION</h2>
<p>Displays the manifest list or image index stored using the specified image name.</p>
 <h2>RETURN VALUE</h2>
<p>A formatted JSON representation of the manifest list or image index.</p>
 <h2>OPTIONS</h2>
<p><b>--authfile</b> <i>path</i></p>

<p>Path of the authentication file. Default is ${XDG_RUNTIME_DIR}/containers/auth.json, which is set using <b>buildah login</b>. If the authorization state is not found there, $HOME/.docker/config.json is checked, which is set using <b>docker login</b>.</p>

<p><b>--tls-verify</b> <i>bool-value</i></p>

<p>Require HTTPS and verification of certificates when talking to container registries (defaults to true). TLS verification cannot be used when talking to an insecure registry.</p>
 <h2>EXAMPLE</h2>
<pre>buildah manifest inspect mylist:v1.11
</pre>
 <h2>SEE ALSO</h2>
<p>buildah(1), buildah-manifest(1), buildah-manifest-create(1), buildah-manifest-add(1), buildah-manifest-remove(1), buildah-manifest-annotate(1), buildah-manifest-push(1), buildah-rmi(1)</p>
