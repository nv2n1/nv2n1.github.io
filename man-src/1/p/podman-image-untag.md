---
title: "podman-image-untag(1)"
name: "podman-image-untag"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-image-untag/"
description: "podman-untag – Remove one or more names from a locally-stored image"
---

<p>podman-untag – Remove one or more names from a locally-stored image</p>
 <h2>SYNOPSIS</h2>
<p>podman untag image [name[:tag]...]</p><p>podman image untag image [name[:tag]...]</p><h2>DESCRIPTION</h2>
<p>Remove one or more names from an image in the local storage. The image can be referred to by ID or reference. If no name is specified, all names are removed from the image. If a specified name is a short name and does not include a registry, <b>localhost/</b> is prefixed (e.g., <b>fedora</b> -&gt; <b>localhost/fedora</b>). If a specified name does not include a tag, <b>:latest</b> is appended (e.g., <b>localhost/fedora</b> -&gt; <b>localhost/fedora:latest</b>).</p>
 <h2>OPTIONS</h2> <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h2>EXAMPLES</h2>
<p>Remove all tags from the specified image.</p>

<pre>$ podman untag 0e3bbc2
</pre>

<p>Remove tag from specified image.</p>

<pre>$ podman untag imageName:latest otherImageName:latest
</pre>

<p>Remove multiple tags from the specified image.</p>

<pre>$ podman untag httpd myhttpd myregistryhost:5000/fedora/httpd:v2
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b></p>
 <h2>HISTORY</h2>
<p>December 2019, Originally compiled by Sascha Grunert sgrunert@suse.com ⟨mailto:sgrunert@suse.com⟩</p>
