---
title: "podman-image-exists(1)"
name: "podman-image-exists"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-image-exists/"
description: "podman-image-exists – Check if an image exists in local storage"
---

<p>podman-image-exists – Check if an image exists in local storage</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman image exists image</code></pre><h2>DESCRIPTION</h2>
<p><b>podman image exists</b> checks if an image exists in local storage. The <b>ID</b> or <b>Name</b> of the image may be used as input. Podman returns an exit code of <b>0</b> when the image is found. A <b>1</b> is returned otherwise. An exit code of <b>125</b> indicates there was an issue accessing the local storage.</p>
 <h2>OPTIONS</h2> <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h2>EXAMPLES</h2>
<p>Check if an image called <b>webclient</b> exists in local storage (the image does actually exist):</p>

<pre>$ podman image exists webclient
$ echo $?
0
</pre>

<p>Check if an image called <b>webbackend</b> exists in local storage (the image does not actually exist):</p>

<pre>$ podman image exists webbackend
$ echo $?
1
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-image(1)</b></p>
 <h2>HISTORY</h2>
<p>November 2018, Originally compiled by Brent Baude (bbaude at redhat dot com)</p>
