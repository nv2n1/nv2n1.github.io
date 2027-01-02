---
title: "buildah-manifest-rm(1)"
name: "buildah-manifest-rm"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-manifest-rm/"
description: "buildah-manifest-rm – Removes one or more manifest lists."
---

<p>buildah-manifest-rm – Removes one or more manifest lists.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah manifest rm [listNameOrIndexName ...]</code></pre><h2>DESCRIPTION</h2>
<p>Removes one or more locally stored manifest lists.</p>
 <h2>EXAMPLE</h2>
<p>buildah manifest rm</p>

<p>buildah manifest-rm listID1 listID2</p>

<p><b>storage.conf</b> (<b>/etc/containers/storage.conf</b>)</p>

<p>storage.conf is the storage configuration file for all tools using containers/storage</p>

<p>The storage configuration file specifies all of the available container storage options for tools using shared container storage.</p>
 <h2>SEE ALSO</h2>
<p>buildah(1), containers-storage.conf(5), buildah-manifest(1)</p>
