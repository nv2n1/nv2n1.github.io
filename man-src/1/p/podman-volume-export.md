---
title: "podman-volume-export(1)"
name: "podman-volume-export"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-volume-export/"
description: "podman-volume-export – Export volume to external tar"
---

<p>podman-volume-export – Export volume to external tar</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman volume export [options] volume</code></pre><h2>DESCRIPTION</h2>
<p><b>podman volume export</b> exports the contents of a podman volume and saves it as a tarball on the local machine. <b>podman volume export</b> writes to STDOUT by default and can be redirected to a file using the <b>--output</b> flag.</p>

<p><b>podman volume export [OPTIONS] VOLUME</b></p>
 <h2>OPTIONS</h2> <h3><b>--help</b></h3>
<p>Print usage statement</p>
 <h3><b>--output</b>, <b>-o</b>=<i>file</i></h3>
<p>Write to a file, default is STDOUT</p>
 <h2>EXAMPLES</h2>
<p>Export named volume content into the specified file.</p>

<pre>$ podman volume export myvol --output myvol.tar
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-volume(1)</b>, <b>podman-volume-import(1)</b></p>
