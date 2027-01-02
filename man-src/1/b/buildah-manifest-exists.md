---
title: "buildah-manifest-exists(1)"
name: "buildah-manifest-exists"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-manifest-exists/"
description: "buildah-manifest-exists – Check if the given manifest list exists in local storage"
---

<p>buildah-manifest-exists – Check if the given manifest list exists in local storage</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah manifest exists manifest</code></pre><h2>DESCRIPTION</h2>
<p><b>buildah manifest exists</b> checks if a manifest list exists in local storage. Buildah will return an exit code of <b>0</b> when the manifest list is found. A <b>1</b> will be returned otherwise. An exit code of <b>125</b> indicates there was another issue.</p>
 <h2>OPTIONS</h2> <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement.</p>
 <h2>EXAMPLE</h2>
<p>Check if a manifest list called <b>list1</b> exists (the manifest list does actually exist).</p>

<pre>$ buildah manifest exists list1
$ echo $?
0
$
</pre>

<p>Check if an manifest called <b>mylist</b> exists (the manifest list does not actually exist).</p>

<pre>$ buildah manifest exists mylist
$ echo $?
1
$
</pre>
 <h2>SEE ALSO</h2>
<p><b>buildah(1)</b>, <b>buildah-manifest(1)</b></p>
