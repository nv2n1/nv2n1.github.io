---
title: "podman-image-rm(1)"
name: "podman-image-rm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-image-rm/"
description: "podman-rmi – Remove one or more locally stored images"
---

<p>podman-rmi – Remove one or more locally stored images</p>
 <h2>SYNOPSIS</h2>
<p>podman rmi [options] image [...]</p><p>podman image rm [options] image [...]</p><h2>DESCRIPTION</h2>
<p>Removes one or more locally stored images. Passing an argument <i>image</i> deletes it, along with any of its dangling parent images. A dangling image is an image without a tag and without being referenced by another image.</p>

<p>Note: To delete an image from a remote registry, use the <b>skopeo delete</b> command. Some registries do not allow users to delete an image via a CLI remotely.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Remove all images in the local storage.</p>
 <h3><b>--force</b>, <b>-f</b></h3>
<p>This option causes Podman to remove all containers that are using the image before removing the image from the system.</p>
 <h3><b>--ignore</b>, <b>-i</b></h3>
<p>If a specified image does not exist in the local storage, ignore it and do not throw an error.</p>
 <h3><b>--no-prune</b></h3>
<p>This option does not remove dangling parents of the specified image.</p>
 <h2>EXAMPLES</h2>
<p>Remove an image by its short ID</p>

<pre>$ podman rmi c0ed59d05ff7
</pre>

<p>Remove an image and its associated containers.</p>

<pre>$ podman rmi --force imageID
</pre>

<p>Remove multiple images by their shortened IDs.</p>

<pre>$ podman rmi c4dfb1609ee2 93fd78260bd1 c0ed59d05ff7
</pre>

<p>Remove all images and containers.</p>

<pre>$ podman rmi -a -f
</pre>

<p>Remove an absent image with and without the <b>--ignore</b> flag.</p>

<pre>$ podman rmi --ignore nothing
$ podman rmi nothing
Error: nothing: image not known
</pre>

<p>Remove an image but keep any parents of it.</p>

<pre>podman rmi --no-prune d29200bf974d
Deleted: d29200bf974dbc48dc66c23c4031548531b6b5943e5f25ee7bda232e3b6b27f4
</pre>
 <h2>Exit Status</h2>
<p><b>0</b> All specified images removed</p>

<p><b>1</b> One of the specified images did not exist, and no other failures</p>

<p><b>2</b> One of the specified images has child images or is being used by a container</p>

<p><b>125</b> The command fails for any other reason</p>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>skopeo-delete(1)</b></p>
 <h2>HISTORY</h2>
<p>March 2017, Originally compiled by Dan Walsh dwalsh@redhat.com ⟨mailto:dwalsh@redhat.com⟩</p>
