---
title: "podman-image-scp(1)"
name: "podman-image-scp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-image-scp/"
description: "podman-image-scp – Securely copy an image from one host to another"
---

<p>podman-image-scp – Securely copy an image from one host to another</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman image scp [options] name[:tag]</code></pre><h2>DESCRIPTION</h2>
<p><b>podman image scp</b> copies container images between hosts on a network. This command can copy images to the remote host or from the remote host as well as between two remote hosts. Note: <b>::</b> is used to specify the image name depending on Podman is saving or loading. Images can also be transferred from rootful to rootless storage on the same machine without using sshd. This feature is not supported on the remote client, including Mac and Windows (excluding WSL2) machines.</p>

<p><b>podman image scp [GLOBAL OPTIONS]</b></p>

<p><b>podman image</b> <i>scp [OPTIONS] NAME[:TAG] [HOSTNAME::]</i></p>

<p><b>podman image</b> <i>scp [OPTIONS] [HOSTNAME::]IMAGENAME</i></p>

<p><b>podman image</b> <i>scp [OPTIONS] [HOSTNAME::]IMAGENAME [HOSTNAME::]</i></p>
 <h2>OPTIONS</h2> <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>Suppress the output</p>
 <h2>EXAMPLES</h2>
<p>Copy specified image to local storage:</p>

<pre>$ podman image scp alpine
Loaded image: docker.io/library/alpine:latest
</pre>

<p>Copy specified image from local storage to remote connection:</p>

<pre>$ podman image scp alpine Fedora::/home/charliedoern/Documents/alpine
Getting image source signatures
Copying blob 72e830a4dff5 done
Copying config 85f9dc67c7 done
Writing manifest to image destination
Storing signatures
Loaded image: docker.io/library/alpine:latest
</pre>

<p>Copy specified image from remote connection to remote connection:</p>

<pre>$ podman image scp Fedora::alpine RHEL::
Loaded image: docker.io/library/alpine:latest
</pre>

<p>Copy specified image via ssh to local storage:</p>

<pre>$ podman image scp charliedoern@192.168.68.126:22/run/user/1000/podman/podman.sock::alpine
WARN[0000] Unknown connection name given. Please use system connection add to specify the default remote socket location
Getting image source signatures
Copying blob 9450ef9feb15 [--------------------------------------] 0.0b / 0.0b
Copying config 1f97f0559c done
Writing manifest to image destination
Storing signatures
Loaded image: docker.io/library/alpine:latest
</pre>

<p>Copy specified image from root account to user accounts local storage:</p>

<pre>$ sudo podman image scp root@localhost::alpine username@localhost::
Copying blob e2eb06d8af82 done
Copying config 696d33ca15 done
Writing manifest to image destination
Storing signatures
Getting image source signatures
Copying blob 5eb901baf107 skipped: already exists
Copying config 696d33ca15 done
Writing manifest to image destination
Storing signatures
Loaded image: docker.io/library/alpine:latest
</pre>

<p>Copy specified image from root account to local storage:</p>

<pre>$ sudo podman image scp root@localhost::alpine
Copying blob e2eb06d8af82 done
Copying config 696d33ca15 done
Writing manifest to image destination
Storing signatures
Getting image source signatures
Copying blob 5eb901baf107
Copying config 696d33ca15 done
Writing manifest to image destination
Storing signatures
Loaded image: docker.io/library/alpine:latest
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-load(1)</b>, <b>podman-save(1)</b>, <b>podman-remote(1)</b>, <b>podman-system-connection-add(1)</b>, <b>containers.conf(5)</b>, <b>containers-transports(5)</b></p>
 <h2>HISTORY</h2>
<p>July 2021, Originally written by Charlie Doern cdoern@redhat.com ⟨mailto:cdoern@redhat.com⟩</p>
