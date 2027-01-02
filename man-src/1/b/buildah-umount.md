---
title: "buildah-umount(1)"
name: "buildah-umount"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-umount/"
description: "buildah-umount – Unmount the root file system on the specified working containers."
---

<p>buildah-umount – Unmount the root file system on the specified working containers.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah umount [options] [container ...]</code></pre><h2>DESCRIPTION</h2>
<p>Unmounts the root file system on the specified working containers.</p>
 <h2>OPTIONS</h2>
<p><b>--all</b>, <b>-a</b></p>

<p>All of the currently mounted containers will be unmounted.</p>
 <h2>EXAMPLE</h2>
<p>buildah umount containerID</p>

<p>buildah umount containerID1 containerID2 containerID3</p>

<p>buildah umount --all</p>
 <h2>SEE ALSO</h2>
<p>buildah(1), buildah-umount(1)</p>
