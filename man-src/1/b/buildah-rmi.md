---
title: "buildah-rmi(1)"
name: "buildah-rmi"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-rmi/"
description: "buildah-rmi – Removes one or more images."
---

<p>buildah-rmi – Removes one or more images.</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah rmi [image ...]</code></pre><h2>DESCRIPTION</h2>
<p>Removes one or more locally stored images. Passing an argument <i>image</i> deletes it, along with any of its dangling (untagged) parent images.</p>
 <h2>LIMITATIONS</h2>
<ul> <li>If the image was pushed to a directory path using the 'dir:' transport, the rmi command can not remove the image. Instead, standard file system commands should be used.</li> <li>If <i>imageID</i> is a name, but does not include a registry name, buildah will attempt to find and remove the named image using the registry name <i>localhost</i>, if no such image is found, it will search for the intended image by attempting to expand the given name using the names of registries provided in the system's registries configuration file, registries.conf.</li> <li>If the <i>imageID</i> refers to a <i>manifest list</i> or <i>image index</i>, this command will <b></b><i>not</i><b></b><i> do what you expect! This command will remove the images</i> <i>associated with the </i><i>manifest list</i><i> or </i><i>index</i><i> (not the manifest list/image index</i> <i>itself). To remove that, use the </i><b>buildah manifest rm</b> subcommand instead.  </li>
</ul> <h2>OPTIONS</h2>
<p><b>--all</b>, <b>-a</b></p>

<p>All local images will be removed from the system that do not have containers using the image as a reference image. An image name or id cannot be provided when this option is used. Read/Only images configured by modifying the &quot;additionalimagestores&quot; in the /etc/containers/storage.conf file, can not be removed.</p>

<p><b>--force</b>, <b>-f</b></p>

<p>This option will cause Buildah to remove all containers that are using the image before removing the image from the system.</p>

<p><b>--prune</b>, <b>-p</b></p>

<p>All local images will be removed from the system that do not have a tag and do not have a child image pointing to them. An image name or id cannot be provided when this option is used.</p>
 <h2>EXAMPLE</h2>
<p>buildah rmi imageID</p>

<p>buildah rmi --all</p>

<p>buildah rmi --all --force</p>

<p>buildah rmi --prune</p>

<p>buildah rmi --force imageID</p>

<p>buildah rmi imageID1 imageID2 imageID3</p>
 <h2>Files</h2>
<p><b>registries.conf</b> (<b>/etc/containers/registries.conf</b>)</p>

<p>registries.conf is the configuration file which specifies which container registries should be consulted when completing image names which do not include a registry or domain portion.</p>

<p><b>storage.conf</b> (<b>/etc/containers/storage.conf</b>)</p>

<p>storage.conf is the storage configuration file for all tools using containers/storage</p>

<p>The storage configuration file specifies all of the available container storage options for tools using shared container storage.</p>
 <h2>SEE ALSO</h2>
<p>buildah(1), <a href="/docs/linux/man/5-containers-registries-conf/">containers-registries.conf</a>(5), containers-storage.conf(5)</p>
