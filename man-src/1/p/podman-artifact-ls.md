---
title: "podman-artifact-ls(1)"
name: "podman-artifact-ls"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-artifact-ls/"
description: "podman-artifact-ls – List OCI artifacts in local store"
---

<p>podman-artifact-ls – List OCI artifacts in local store</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman artifact ls [options]</code></pre><h2>DESCRIPTION</h2>
<p>List all local artifacts in your local store.</p>
 <h2>OPTIONS</h2> <h3><b>--format</b></h3>
<p>Print results with a Go template.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Created</td> <td>Elapsed time since the artifact was created</td> </tr> <tr> <td>.CreatedAt</td> <td>Full timestamp of when the artifact was created</td> </tr> <tr> <td>.Digest</td> <td>The computed digest of the artifact's manifest</td> </tr> <tr> <td>.Repository</td> <td>Repository name of the artifact</td> </tr> <tr> <td>.Size</td> <td>Size artifact in human readable units</td> </tr> <tr> <td>.Tag</td> <td>Tag of the artifact name</td> </tr> <tr> <td>.VirtualSize</td> <td>Size of artifact in bytes</td> </tr>
</table>
 <h3><b>--no-trunc</b></h3>
<p>Do not truncate the output (default <i>false</i>).</p>
 <h3><b>--noheading</b>, <b>-n</b></h3>
<p>Omit the table headings from the listing.</p>
 <h2>EXAMPLES</h2>
<p>List artifacts in the local store</p>

<pre>$ podman artifact ls
REPOSITORY                TAG         DIGEST         CREATED          SIZE
quay.io/artifact/foobar1  latest      ab609fad386d   6 hours ago      2.097GB
quay.io/artifact/foobar2  special     cd734b558ceb   53 seconds ago   12.58MB
</pre>

<p>List artifacts in the local store without truncating the digest</p>

<pre>$ podman artifact ls --no-trunc
REPOSITORY                TAG         DIGEST                                                              CREATED          SIZE
quay.io/artifact/foobar1  latest      ab609fad386df1433f461b0643d9cf575560baf633809dcc9c190da6cc3a3c29    6 hours ago      2.097GB
quay.io/artifact/foobar2  special     cd734b558ceb8ccc0281ca76530e1dea1eb479407d3163f75fb601bffb6f73d0    53 seconds ago   12.58MB
</pre>

<p>List artifacts in the local store without the title header</p>

<pre>$ podman artifact ls --noheading
quay.io/artifact/foobar1  latest      ab609fad386d   6 hours ago      2.097GB
quay.io/artifact/foobar2  special     cd734b558ceb   53 seconds ago   12.58MB
</pre>

<p>List artifact digests and size using a --format</p>

<pre>$ podman artifact ls --format &quot;{{.Digest}} {{.Size}}&quot;
ab609fad386d 2.097GB
cd734b558ceb 12.58MB
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-artifact(1)</b></p>
 <h2>HISTORY</h2>
<p>Jan 2025, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>
