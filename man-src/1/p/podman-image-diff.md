---
title: "podman-image-diff(1)"
name: "podman-image-diff"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-image-diff/"
description: "podman-image-diff – Inspect changes on an image's filesystem"
---

<p>podman-image-diff – Inspect changes on an image's filesystem</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman image diff [options] image [image]</code></pre><h2>DESCRIPTION</h2>
<p>Displays changes on an image's filesystem. The image is compared to its parent layer or the second argument when given.</p>

<p>The output is prefixed with the following symbols:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Symbol</b></td> <td><b>Description</b></td> </tr> <tr> <td>A</td> <td>A file or directory was added.</td> </tr> <tr> <td>D</td> <td>A file or directory was deleted.</td> </tr> <tr> <td>C</td> <td>A file or directory was changed.</td> </tr>
</table>
 <h2>OPTIONS</h2> <h3><b>--format</b></h3>
<p>Alter the output into a different format. The only valid format for <b>podman image diff</b> is <b>json</b>.</p>
 <h2>EXAMPLES</h2>
<p>Display image differences from images parent layer:</p>

<pre>$ podman image diff redis:old
C /usr
C /usr/local
C /usr/local/bin
A /usr/local/bin/docker-entrypoint.sh
</pre>

<p>Display image differences between two different images in JSON format:</p>

<pre>$ podman image diff --format json redis:old redis:alpine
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
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-image(1)</b></p>
 <h2>HISTORY</h2>
<p>August 2017, Originally compiled by Ryan Cole rycole@redhat.com ⟨mailto:rycole@redhat.com⟩</p>
