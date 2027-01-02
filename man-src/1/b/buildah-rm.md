---
title: "buildah-rm(1)"
name: "buildah-rm"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-rm/"
description: "buildah-rm – Removes one or more working containers."
---

<p>buildah-rm – Removes one or more working containers.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah rm [container ...]</code></pre><h2>DESCRIPTION</h2>
<p>Removes one or more working containers, unmounting them if necessary.</p>
 <h2>OPTIONS</h2>
<p><b>--all</b>, <b>-a</b></p>

<p>All Buildah containers will be removed. Buildah containers are denoted with an '*' in the 'BUILDER' column listed by the command 'buildah containers'.A container name or id cannot be provided when this option is used.</p>
 <h2>EXAMPLE</h2>
<p>buildah rm containerID</p>

<p>buildah rm containerID1 containerID2 containerID3</p>

<p>buildah rm --all</p>
 <h2>SEE ALSO</h2>
<p>buildah(1)</p>
