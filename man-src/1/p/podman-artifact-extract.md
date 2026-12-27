---
title: "podman-artifact-extract(1)"
name: "podman-artifact-extract"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-artifact-extract/"
description: "podman-artifact-extract – Extract an OCI artifact to a local path"
---

<p>podman-artifact-extract – Extract an OCI artifact to a local path</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman artifact extract artifact target</code></pre><h2>DESCRIPTION</h2>
<p>Extract the blobs of an OCI artifact to a local file or directory.</p>

<p>If the target path is a file or does not exist, the artifact must either consist of one blob (layer) or if it has multiple blobs (layers) then the <b>--digest</b> or <b>--title</b> option must be used to select only a single blob. If the file already exists it will be overwritten.</p>

<p>If the target is a directory (it must exist), all blobs will be copied to the target directory. As the target file name the value from the <b>org.opencontainers.image.title</b> annotation is used. If the annotation is missing, the target file name will be the digest of the blob (with <b>:</b> replaced by <b>-</b> in the name). If the target file already exists in the directory, it will be overwritten.</p>
 <h2>OPTIONS</h2> <h3><b>--digest</b>=<b>digest</b></h3>
<p>When extracting blobs from the artifact only use the one with the specified digest. If the target is a directory then the digest is always used as file name instead even when the title annotation exists on the blob. Conflicts with <b>--title</b>.</p>
 <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h3><b>--title</b>=<b>title</b></h3>
<p>When extracting blobs from the artifact only use the one with the specified title. It looks for the <b>org.opencontainers.image.title</b> annotation and compares that against the given title. Conflicts with <b>--digest</b>.</p>
 <h2>EXAMPLES</h2>
<p>Extract an artifact with a single blob</p>

<pre>$ podman artifact extract quay.io/artifact/foobar1:test /tmp/myfile
</pre>

<p>Extract an artifact with multiple blobs</p>

<pre>$ podman artifact extract quay.io/artifact/foobar2:test /tmp/mydir
$ ls /tmp/mydir
CONTRIBUTING.md  README.md
</pre>

<p>Extract only a single blob from an artifact with multiple blobs</p>

<pre>$ podman artifact extract --title README.md quay.io/artifact/foobar2:test /tmp/mydir
$ ls /tmp/mydir
README.md
</pre>

<p>Or using the digest instead of the title</p>

<pre>$ podman artifact extract --digest sha256:c0594e012b17fd9e6548355ceb571a79613f7bb988d7d883f112513601ac6e9a quay.io/artifact/foobar2:test /tmp/mydir
$ ls /tmp/mydir
README.md
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-artifact(1)</b></p>
 <h2>HISTORY</h2>
<p>Feb 2025, Originally compiled by Paul Holzinger pholzing@redhat.com ⟨mailto:pholzing@redhat.com⟩</p>
