---
title: "podman-diff(1)"
name: "podman-diff"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-diff/"
description: "podman-diff – Inspect changes on a container or image's filesystem"
---

<p>podman-diff – Inspect changes on a container or image's filesystem</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman diff [options] container|image [container|image]</code></pre><h2>DESCRIPTION</h2>
<p>Displays changes on a container or image's filesystem. The container or image is compared to its parent layer or the second argument when given.</p>

<p>The output is prefixed with the following symbols:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Symbol</b></td> <td><b>Description</b></td> </tr> <tr> <td>A</td> <td>A file or directory was added.</td> </tr> <tr> <td>D</td> <td>A file or directory was deleted.</td> </tr> <tr> <td>C</td> <td>A file or directory was changed.</td> </tr>
</table>
 <h2>OPTIONS</h2> <h3><b>--format</b></h3>
<p>Alter the output into a different format. The only valid format for <b>podman diff</b> is <b>json</b>.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h2>EXAMPLES</h2>
<p>Show container-modified files versus the container's image:</p>

<pre>$ podman diff container1
A /myscript.sh
</pre>

<p>Show container-modified files versus the container's image in JSON format:</p>

<pre>$ podman diff --format json myimage
{
  &quot;changed&quot;: [
    &quot;/usr&quot;,
    &quot;/usr/local&quot;,
    &quot;/usr/local/bin&quot;
  ],
  &quot;added&quot;: [
    &quot;/usr/local/bin/docker-entrypoint.sh&quot;
  ]
}
</pre>

<p>Show the difference between the specified container and the image:</p>

<pre>$ podman diff container1 image1
A /test
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-container-diff(1)</b>, <b>podman-image-diff(1)</b></p>
 <h2>HISTORY</h2>
<p>August 2017, Originally compiled by Ryan Cole rycole@redhat.com ⟨mailto:rycole@redhat.com⟩</p>
