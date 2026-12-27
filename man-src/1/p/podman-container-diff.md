---
title: "podman-container-diff(1)"
name: "podman-container-diff"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-diff/"
description: "podman-container-diff – Inspect changes on a container's filesystem"
---

<p>podman-container-diff – Inspect changes on a container's filesystem</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman container diff [options] container [container]</code></pre><h2>DESCRIPTION</h2>
<p>Displays changes on a container's filesystem. The container is compared to its parent layer or the second argument when given.</p>

<p>The output is prefixed with the following symbols:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Symbol</b></td> <td><b>Description</b></td> </tr> <tr> <td>A</td> <td>A file or directory was added.</td> </tr> <tr> <td>D</td> <td>A file or directory was deleted.</td> </tr> <tr> <td>C</td> <td>A file or directory was changed.</td> </tr>
</table>
 <h2>OPTIONS</h2> <h3><b>--format</b></h3>
<p>Alter the output into a different format. The only valid format for <b>podman container diff</b> is <b>json</b>.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h2>EXAMPLES</h2>
<pre># podman container diff container1
C /usr
C /usr/local
C /usr/local/bin
A /usr/local/bin/docker-entrypoint.sh
</pre>

<pre>$ podman container diff --format json container1 container2
{
     &quot;added&quot;: [
          &quot;/test&quot;
     ]
}
</pre>

<pre>$ podman container diff --latest
C /etc
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-container(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2021, Originally compiled by Paul Holzinger pholzing@redhat.com ⟨mailto:pholzing@redhat.com⟩</p>
