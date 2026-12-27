---
title: "podman-container-export(1)"
name: "podman-container-export"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-export/"
description: "podman-export – Export a container's filesystem contents as a tar archive"
---

<p>podman-export – Export a container's filesystem contents as a tar archive</p>
 <h2>SYNOPSIS</h2>
<p>podman export [options] container</p><p>podman container export [options] container</p><h2>DESCRIPTION</h2>
<p><b>podman export</b> exports the filesystem of a container and saves it as a tarball on the local machine. <b>podman export</b> writes to STDOUT by default and can be redirected to a file using the <b>--output</b> flag. The image of the container exported by <b>podman export</b> can be imported by <b>podman import</b>. To export image(s) with parent layers, use <b>podman save</b>. Note: <b>:</b> is a restricted character and cannot be part of the file name.</p>

<p><b>podman [GLOBAL OPTIONS]</b></p>

<p><b>podman export [GLOBAL OPTIONS]</b></p>

<p><b>podman export [OPTIONS] CONTAINER</b></p>
 <h2>OPTIONS</h2> <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h3><b>--output</b>, <b>-o</b></h3>
<p>Write to a file, default is STDOUT</p>
 <h2>EXAMPLES</h2>
<p>Export container into specified tar ball:</p>

<pre>$ podman export -o redis-container.tar 883504668ec465463bc0fe7e63d53154ac3b696ea8d7b233748918664ea90e57
</pre>

<p>Export container to stdout:</p>

<pre>$ podman export 883504668ec465463bc0fe7e63d53154ac3b696ea8d7b233748918664ea90e57 &gt; redis-container.tar
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-import(1)</b></p>
 <h2>HISTORY</h2>
<p>August 2017, Originally compiled by Urvashi Mohnani umohnani@redhat.com ⟨mailto:umohnani@redhat.com⟩</p>
