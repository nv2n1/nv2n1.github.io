---
title: "podman-image-tag(1)"
name: "podman-image-tag"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-image-tag/"
description: "podman-tag – Add an additional name to a local image"
---

<p>podman-tag – Add an additional name to a local image</p>
 <h2>SYNOPSIS</h2>
<p>podman tag image[:tag] [target-name[:tag]...] [options]</p><p>podman image tag image[:tag] [target-name[:tag]...] [options]</p><h2>DESCRIPTION</h2>
<p>Assigns a new image name to an existing image. A full name refers to the entire image name, including the optional <i>tag</i> after the <b>:</b>. If there is no <i>tag</i> provided, then Podman defaults to <b>latest</b> for both the <i>image</i> and the <i>target-name</i>.</p>
 <h2>OPTIONS</h2> <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h2>EXAMPLES</h2>
<p>Tag specified image with an image name defaulting to :latest.</p>

<pre>$ podman tag 0e3bbc2 fedora:latest
</pre>

<p>Tag specified image with fully specified image name.</p>

<pre>$ podman tag httpd myregistryhost:5000/fedora/httpd:v2
</pre>

<p>Tag specified image with multiple tags.</p>

<pre>$ podman tag mymariadb mycontainerregistry.io/namespace/mariadb:10 mycontainerregistry.io/namespace/mariadb:10.11 mycontainerregistry.io/namespace/mariadb:10.11.12
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b></p>
 <h2>HISTORY</h2>
<p>December 2019, Update description to refer to 'name' instead of 'alias' by Sascha Grunert sgrunert@suse.com ⟨mailto:sgrunert@suse.com⟩ July 2017, Originally compiled by Ryan Cole rycole@redhat.com ⟨mailto:rycole@redhat.com⟩</p>
