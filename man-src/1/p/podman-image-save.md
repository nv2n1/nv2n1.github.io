---
title: "podman-image-save(1)"
name: "podman-image-save"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-image-save/"
description: "podman-save – Save image(s) to an archive"
---

<p>podman-save – Save image(s) to an archive</p>
 <h2>SYNOPSIS</h2>
<p>podman save [options] name[:tag]</p><p>podman image save [options] name[:tag]</p><h2>DESCRIPTION</h2>
<p><b>podman save</b> saves an image to a local file or directory. <b>podman save</b> writes to STDOUT by default and can be redirected to a file using the <b>output</b> flag. The <b>quiet</b> flag suppresses the output when set. <b>podman save</b> saves parent layers of the image(s) and the image(s) can be loaded using <b>podman load</b>. To export the containers, use the <b>podman export</b>. Note: <b>:</b> is a restricted character and cannot be part of the file name.</p>
 <h2>OPTIONS</h2> <h3><b>--compress</b></h3>
<p>Compress tarball image layers when pushing to a directory using the 'dir' transport. (default is same compression type, compressed or uncompressed, as source)</p>

<p>Note: This flag can only be set with <b>--format=docker-dir</b>.</p>
 <h3><b>--format</b>=<i>format</i></h3>
<p>An image format to produce, one of:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Format</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>docker-archive</b></td> <td>A tar archive interoperable with <b>docker load(1)</b> (the default)</td> </tr> <tr> <td><b>oci-archive</b></td> <td>A tar archive using the OCI Image Format</td> </tr> <tr> <td><b>oci-dir</b></td> <td>A directory using the OCI Image Format</td> </tr> <tr> <td><b>docker-dir</b></td> <td><b>dir</b> transport (see <b>containers-transports(5)</b>) with v2s2 manifest type</td> </tr>
</table>
 <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h3><b>--multi-image-archive</b>, <b>-m</b></h3>
<p>Allow for creating archives with more than one image. Additional names are interpreted as images instead of tags. Only supported for <b>--format=docker-archive</b>. The default for this option can be modified via the <b>multi_image_archive=&quot;true&quot;|&quot;false&quot;</b> flag in containers.conf.</p>
 <h3><b>--output</b>, <b>-o</b>=<i>file</i></h3>
<p>Write to a file, default is STDOUT</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>Suppress the output</p>
 <h3><b>--uncompressed</b></h3>
<p>Accept uncompressed layers when using one of the OCI formats.</p>
 <h2>EXAMPLES</h2>
<p>Save image to a local file without displaying progress.</p>

<pre>$ podman save --quiet -o alpine.tar alpine:2.6
</pre>

<p>Save image to stdout and redirect content via shell.</p>

<pre>$ podman save alpine &gt; alpine-all.tar
</pre>

<p>Save image in oci-archive format to the local file.</p>

<pre>$ podman save -o oci-alpine.tar --format oci-archive alpine
</pre>

<p>Save image compressed in docker-dir format.</p>

<pre>$ podman save --compress --format docker-dir -o alp-dir alpine
Getting image source signatures
Copying blob sha256:2fdfe1cd78c20d05774f0919be19bc1a3e4729bce219968e4188e7e0f1af679d
 1.97 MB / 1.97 MB [========================================================] 0s
Copying config sha256:501d1a8f0487e93128df34ea349795bc324d5e0c0d5112e08386a9dfaff620be
 584 B / 584 B [============================================================] 0s
Writing manifest to image destination
Storing signatures
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-load(1)</b>, <b>containers.conf(5)</b>, <b>containers-transports(5)</b></p>
 <h2>HISTORY</h2>
<p>July 2017, Originally compiled by Urvashi Mohnani umohnani@redhat.com ⟨mailto:umohnani@redhat.com⟩</p>
