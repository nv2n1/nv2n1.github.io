---
title: "podman-manifest-create(1)"
name: "podman-manifest-create"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-manifest-create/"
description: "podman-manifest-create – Create a manifest list or image index"
---

<p>podman-manifest-create – Create a manifest list or image index</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman manifest create [options] listnameorindexname [imagename ...]</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new manifest list and stores it as an image in local storage using the specified name.</p>

<p>If additional images are specified, they are added to the newly-created list or index.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b></h3>
<p>If any of the images added to the new list or index are themselves lists or indexes, add all of their contents. By default, only one image from such a list is added to the newly-created list or index.</p>
 <h3><b>--amend</b>, <b>-a</b></h3>
<p>If a manifest list named <i>listnameorindexname</i> already exists, modify the preexisting list instead of exiting with an error. The contents of <i>listnameorindexname</i> are not modified if no *imagename*s are given.</p>
 <h3><b>--annotation</b>=<i>value</i></h3>
<p>Set an annotation on the newly-created image index.</p>
 <h3><b>--tls-verify</b></h3>
<p>Require HTTPS and verify certificates when contacting registries (default: <b>true</b>). If explicitly set to <b>true</b>, TLS verification is used. If set to <b>false</b>, TLS verification is not used. If not specified, TLS verification is used unless the target registry is listed as an insecure registry in <b>containers-registries.conf(5)</b></p>
 <h2>EXAMPLES</h2>
<p>Create the specified manifest.</p>

<pre>podman manifest create mylist:v1.11
9cfd24048d5fc80903f088f1531a21bff01172abe66effa8941a4c2308dc745f
</pre>

<p>Create the specified manifest manifest or modify it if it previously exist.</p>

<pre>podman manifest create --amend mylist:v1.11
9cfd24048d5fc80903f088f1531a21bff01172abe66effa8941a4c2308dc745f
</pre>

<p>Create the named manifest including the specified image matching the current platform.</p>

<pre>podman manifest create mylist:v1.11 docker://fedora
5c2bc76bfb4ba6665a7973f7e1c05ee0536b4580637f27adc9fa5a4b2bc03cf1
</pre>

<p>Create the named manifest including all images referred to with the specified image reference.</p>

<pre>podman manifest create --all mylist:v1.11 docker://fedora
30330571e79c65288a4fca421d9aed29b0210d57294d9c2056743fdcf6e3967b
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-manifest(1)</b></p>
