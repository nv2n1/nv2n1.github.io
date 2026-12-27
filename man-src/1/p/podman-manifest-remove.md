---
title: "podman-manifest-remove(1)"
name: "podman-manifest-remove"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-manifest-remove/"
description: "podman-manifest-remove – Remove an item from a manifest list or image index"
---

<p>podman-manifest-remove – Remove an item from a manifest list or image index</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman manifest remove listnameorindexname digest</code></pre><h2>DESCRIPTION</h2>
<p>Removes the item with the specified digest from the specified manifest list or image index.</p>
 <h2>RETURN VALUE</h2>
<p>The list image's ID and the digest of the removed image's manifest.</p>
 <h2>EXAMPLE</h2>
<p>Remove specified digest from the manifest list:</p>

<pre>podman manifest remove mylist:v1.11 sha256:cb8a924afdf0229ef7515d9e5b3024e23b3eb03ddbba287f4a19c6ac90b8d221
podman manifest remove e604eabaaee4858232761b4fef84e2316ed8f93e15eceafce845966ee3400036 sha256:cb8a924afdf0229ef7515d9e5b3024e23b3eb03ddbba287f4a19c6ac90b8d221
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-manifest(1)</b></p>
