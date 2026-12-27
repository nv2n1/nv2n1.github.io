---
title: "podman-volume-import(1)"
name: "podman-volume-import"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-volume-import/"
description: "podman-volume-import – Import tarball contents into an existing podman volume"
---

<p>podman-volume-import – Import tarball contents into an existing podman volume</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman volume import volume [source]</code></pre><h2>DESCRIPTION</h2>
<p><b>podman volume import</b> imports the contents of a tarball into the podman volume's mount point. The contents of the volume is merged with the content of the tarball with the latter taking precedence. <b>podman volume import</b> can consume piped input when using <b>-</b> as source path.</p>

<p>The given volume must already exist and is not created by podman volume import.</p>
 <h3><b>--help</b></h3>
<p>Print usage statement</p>
 <h2>EXAMPLES</h2>
<p>Import named volume content from the specified file.</p>

<pre>$ podman volume import myvol test.tar
</pre>

<p>Import named volume content from stdin.</p>

<pre>$ gunzip -c hello.tar.gz | podman volume import myvol -
</pre>

<p>Export the content from named volume and pipe it into the named volume via stdin.</p>

<pre>$ podman volume export oldmyvol | podman volume import myvol -
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-volume(1)</b>, <b>podman-volume-export(1)</b></p>
