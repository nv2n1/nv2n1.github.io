---
title: "podman-container-commit(1)"
name: "podman-container-commit"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-commit/"
description: "podman-commit – Create new image based on the changed container"
---

<p>podman-commit – Create new image based on the changed container</p>
 <h2>SYNOPSIS</h2>
<p>podman commit [options] container [image]</p><p>podman container commit [options] container [image]</p><h2>DESCRIPTION</h2>
<p><b>podman commit</b> creates an image based on a changed <i>container</i>. The author of the image can be set using the <b>--author</b> OPTION. Various image instructions can be configured with the <b>--change</b> OPTION and a commit message can be set using the <b>--message</b> OPTION. The <i>container</i> and its processes aren't paused while the image is committed. If this is not desired, the <b>--pause</b> OPTION can be set to <i>true</i>. When the commit is complete, Podman prints out the ID of the new image.</p>

<p>If <b>image</b> does not begin with a registry name component, <b>localhost</b> is added to the name. If <b>image</b> is not provided, the values for the <b>REPOSITORY</b> and <b>TAG</b> values of the created image is set to <b>&lt;none&gt;</b>.</p>
 <h2>OPTIONS</h2> <h3><b>--author</b>, <b>-a</b>=<i>author</i></h3>
<p>Set the author for the committed image.</p>
 <h3><b>--change</b>, <b>-c</b>=<i>instruction</i></h3>
<p>Apply the following possible instructions to the created image:</p>
<ul> <li><i>CMD</i></li> <li><i>ENTRYPOINT</i></li> <li><i>ENV</i></li> <li><i>EXPOSE</i></li> <li><i>LABEL</i></li> <li><i>ONBUILD</i></li> <li><i>STOPSIGNAL</i></li> <li><i>USER</i></li> <li><i>VOLUME</i></li> <li><i>WORKDIR</i>  </li>
</ul>
<p>Can be set multiple times.</p>
 <h3><b>--config</b>=<i>ConfigBlobFile</i></h3>
<p>Merge the container configuration from the specified file into the configuration for the image as it is being committed. The file contents should be a JSON-encoded version of a Schema2Config structure, which is defined at https://github.com/containers/image/blob/v5.29.0/manifest/docker_schema2.go#L67.</p>
 <h3><b>--format</b>, <b>-f</b>=<b>oci</b> | <i>docker</i></h3>
<p>Set the format of the image manifest and metadata. The currently supported formats are <b>oci</b> and <i>docker</i>. <br/> The default is <b>oci</b>.</p>
 <h3><b>--iidfile</b>=<i>ImageIDfile</i></h3>
<p>Write the image ID to the file.</p>
 <h3><b>--include-volumes</b></h3>
<p>Include in the committed image any volumes added to the container by the <b>--volume</b> or <b>--mount</b> OPTIONS to the <b>podman create</b> and <b>podman run</b> commands. <br/> The default is <b>false</b>.</p>
 <h3><b>--message</b>, <b>-m</b>=<i>message</i></h3>
<p>Set commit message for committed image. <br/> <i>IMPORTANT: The message field is not supported in </i><b>oci</b> format.<b></b></p>
 <h3><b>--pause</b>, <b>-p</b></h3>
<p>Pause the container when creating an image. <br/> The default is <b>false</b>.</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>Suppresses output. <br/> The default is <b>false</b>.</p>
 <h3><b>--squash</b>, <b>-s</b></h3>
<p>Squash newly built layers into a single new layer. <br/> The default is <b>false</b>.</p>
 <h2>EXAMPLES</h2>
<p>Create image from container with entrypoint and label:</p>

<pre>$ podman commit --change CMD=/bin/bash --change ENTRYPOINT=/bin/sh --change &quot;LABEL blue=image&quot; reverent_golick image-committed
Getting image source signatures
Copying blob sha256:b41deda5a2feb1f03a5c1bb38c598cbc12c9ccd675f438edc6acd815f7585b86
 25.80 MB / 25.80 MB [======================================================] 0s
Copying config sha256:c16a6d30f3782288ec4e7521c754acc29d37155629cb39149756f486dae2d4cd
 448 B / 448 B [============================================================] 0s
Writing manifest to image destination
Storing signatures
e3ce4d93051ceea088d1c242624d659be32cf1667ef62f1d16d6b60193e2c7a8
</pre>

<p>Create image from container with commit message:</p>

<pre>$ podman commit -q --message &quot;committing container to image&quot;
reverent_golick image-committed
e3ce4d93051ceea088d1c242624d659be32cf1667ef62f1d16d6b60193e2c7a8
</pre>

<p>Create image from container with author:</p>

<pre>$ podman commit -q --author &quot;firstName lastName&quot; reverent_golick image-committed
e3ce4d93051ceea088d1c242624d659be32cf1667ef62f1d16d6b60193e2c7a8
</pre>

<p>Pause running container while creating image:</p>

<pre>$ podman commit -q --pause=true containerID image-committed
e3ce4d93051ceea088d1c242624d659be32cf1667ef62f1d16d6b60193e2c7a8
</pre>

<p>Create image from container with default image tag:</p>

<pre>$ podman commit containerID
e3ce4d93051ceea088d1c242624d659be32cf1667ef62f1d16d6b60193e2c7a8
</pre>

<p>Create image from container with default required capabilities:</p>

<pre>$ podman commit -q --change LABEL=io.containers.capabilities=setuid,setgid epic_nobel privimage
400d31a3f36dca751435e80a0e16da4859beb51ff84670ce6bdc5edb30b94066
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-run(1)</b>, <b>podman-create(1)</b></p>
 <h3>Troubleshooting</h3>
<p>See podman-troubleshooting(7) for solutions to common issues.</p>
 <h2>HISTORY</h2>
<p>December 2017, Originally compiled by Urvashi Mohnani umohnani@redhat.com ⟨mailto:umohnani@redhat.com⟩</p>
