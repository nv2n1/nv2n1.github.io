---
title: "podman-artifact-add(1)"
name: "podman-artifact-add"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-artifact-add/"
description: "podman-artifact-add – Add an OCI artifact to local artifact store"
---

<p>podman-artifact-add – Add an OCI artifact to local artifact store</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman artifact add [options] artifact-name file [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>Add an OCI artifact to the local store from the local filesystem. You must provide at least one file to create the artifact, but several can also be added.</p>

<p>Artifacts automatically include a creation timestamp in the <b>org.opencontainers.image.created</b> annotation using RFC3339Nano format. When using the <b>--append</b> option, the original creation timestamp is preserved.</p>
 <h2>OPTIONS</h2> <h3><b>--annotation</b>=<i>annotation=value</i></h3>
<p>Set an annotation on the entry for the specified image or artifact.</p>

<p>Note: Set annotations for each file being added. The annotation &quot;org.opencontainers.image.title&quot; is used to name the layer when mounted into a container, this title must be unigue for each artifact layer.</p>
 <h3><b>--append</b>, <b>-a</b></h3>
<p>Append files to an existing artifact. This option cannot be used with the <b>--type</b> option.</p>
 <h3><b>--file-type</b></h3>
<p>Set the media type of the artifact file instead of allowing detection to determine the type</p>
 <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h3><b>--replace</b></h3>
<p>If an artifact with the same name already exists, replace and remove it. The default is <b>false</b>. This option cannot be used with the <b>--append</b> option.</p>
 <h3><b>--type</b></h3>
<p>Set a type for the artifact being added.</p>
 <h2>EXAMPLES</h2>
<p>Add a single file to an artifact</p>

<pre>$ podman artifact add quay.io/myartifact/myml:latest /tmp/foobar.ml
0fe1488ecdef8cc4093e11a55bc048d9fc3e13a4ba846efd24b5a715006c95b3
</pre>

<p>Add OCI artifact to the store with type:</p>

<pre>$ podman artifact add --artifact-type application/com.example.ai --file-type application/vnd.gguf quay.io/myimage/myartifact:latest /home/user/model.gguf
</pre>

<p>Replace an existing artifact with the same name</p>

<pre>$ podman artifact add quay.io/myartifact/myml:latest /tmp/foobar.ml
0fe1488ecdef8cc4093e11a55bc048d9fc3e13a4ba846efd24b5a715006c95b3
</pre>

<p>Add multiple files to an artifact</p>

<pre>$ podman artifact add quay.io/myartifact/myml:latest /tmp/foobar1.ml /tmp/foobar2.ml
1487acae11b5a30948c50762882036b41ac91a7b9514be8012d98015c95ddb78
</pre>

<p>Add files to an existing OCI artifact</p>

<pre>$ podman artifact add --append quay.io/myimage/myartifact:latest /home/user/config.yaml
</pre>

<p>Create artifact with the layer title name being replaced, and then mount into a container.</p>

<pre>podman artifact add --annotation org.opencontainers.image.title=smollm2 quay.io/myreg/smollm2:latest blobs/sha256-4d2396b16114669389d7555c15a1592aad584750310f648edad5ca8c4eccda17
podman run --mount type=artifact,source=quay.io/myreg/smollm2:latest,destination=/mnt fedora ls -l /mnt
smollm2
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-artifact(1)</b></p>
 <h2>HISTORY</h2>
<p>Jan 2025, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>
