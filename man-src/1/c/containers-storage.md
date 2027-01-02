---
title: "containers-storage(1)"
name: "containers-storage"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage/"
description: "containers-storage – Manage layer/image/container storage"
---

<p>containers-storage – Manage layer/image/container storage</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage [subcommand] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>containers-storage</i> command is a front-end for the <i>containers/storage</i> library. While it can be used to manage storage for filesystem layers, images, and containers directly, its main use cases are centered around troubleshooting and querying the state of storage which is being managed by other processes.</p>

<p>Notionally, a complete filesystem layer is composed of a container filesystem and some bookkeeping information. Other layers, <i>children</i> of that layer, default to sharing its contents, but any changes made to the contents of the children are not reflected in the <i>parent</i>. This arrangement is intended to save disk space: by storing the <i>child</i> layer only as a set of changes relative to its <i>parent</i>, the <i>parent</i>'s contents should not need to be duplicated for each of the <i>parent</i>'s <i>children</i>. Of course, each <i>child</i> can have its own <i>children</i>. The contents of <i>parent</i> layers should not be modified.</p>

<p>An <i>image</i> is a reference to a particular <i>layer</i>, along with some bookkeeping information. Presumably, the <i>image</i> points to a <i>layer</i> which has been modified, possibly in multiple steps, from some general-purpose <i>parent</i>, so that it is suitable for running an intended application. Multiple <i>images</i> can reference a single <i>layer</i>, while differing only in the additional bookkeeping information that they carry. The contents of <i>images</i> should be considered read-only.</p>

<p>A <i>container</i> is essentially a <i>layer</i> which is a <i>child</i> of a <i>layer</i> which is referred to by an <i>image</i> (put another way, a <i>container</i> is instantiated from an <i>image</i>), along with some bookkeeping information. They do not have <i>children</i> and their <i>layers</i> can not be directly referred to by <i>images</i>. This ensures that changes to the contents of a <i>container</i>'s layer do not affect other <i>images</i> or <i>layers</i>, so they are considered writeable.</p>

<p>All of <i>layers</i>, <i>images</i>, and <i>containers</i> can have metadata which <i>containers-storage</i> manages attached to them. Generally this metadata is not expected to be large, as it is cached in memory.</p>

<p><i>Images</i> and <i>containers</i> can also have arbitrarily-named data items attached to them. Generally, this data can be larger than metadata, and is not kept in memory unless it is being retrieved or written.</p>

<p>It is expected that signatures which can be used to verify an <i>image</i>'s contents will be stored as data items for that <i>image</i>, along with any template configuration data which is recommended for use in <i>containers</i> which derive from the <i>image</i>. It is also expected that a <i>container</i>'s run-time configuration will be stored as data items.</p>
 <h2>SUB-COMMANDS</h2>
<p>The <i>containers-storage</i> command's features are broken down into several subcommands: <br/> <b>containers-storage add-names(1)</b> Add layer, image, or container name or names</p>

<p><b>containers-storage applydiff(1)</b> Apply a diff to a layer</p>

<p><b>containers-storage applydiff-using-staging-dir(1)</b> Apply a diff to a layer staging the new content first.</p>

<p><b>containers-storage changes(1)</b> Compare two layers</p>

<p><b>containers-storage check(1)</b> Check for and possibly remove damaged layers/images/containers</p>

<p><b>containers-storage container(1)</b> Examine a container</p>

<p><b>containers-storage containers(1)</b> List containers</p>

<p><b>containers-storage create-container(1)</b> Create a new container from an image</p>

<p><b>containers-storage create-image(1)</b> Create a new image using layers</p>

<p><b>containers-storage create-layer(1)</b> Create a new layer</p>

<p><b>containers-storage create-storage-layer(1)</b> Create a new layer in the lower-level storage driver</p>

<p><b>containers-storage delete(1)</b> Delete a layer or image or container, with no safety checks</p>

<p><b>containers-storage delete-container(1)</b> Delete a container, with safety checks</p>

<p><b>containers-storage delete-image(1)</b> Delete an image, with safety checks</p>

<p><b>containers-storage delete-layer(1)</b> Delete a layer, with safety checks</p>

<p><b>containers-storage <a href="/docs/linux/man/1-diff/">diff</a>(1)</b> Compare two layers</p>

<p><b>containers-storage diffsize(1)</b> Compare two layers</p>

<p><b>containers-storage exists(1)</b> Check if a layer or image or container exists</p>

<p><b>containers-storage get-container-data(1)</b> Get data that is attached to a container</p>

<p><b>containers-storage get-image-data(1)</b> Get data that is attached to an image</p>

<p><b>containers-storage image(1)</b> Examine an image</p>

<p><b>containers-storage images(1)</b> List images</p>

<p><b>containers-storage layers(1)</b> List layers</p>

<p><b>containers-storage list-container-data(1)</b> List data items that are attached to a container</p>

<p><b>containers-storage list-image-data(1)</b> List data items that are attached to an image</p>

<p><b>containers-storage metadata(1)</b> Retrieve layer, image, or container metadata</p>

<p><b>containers-storage <a href="/docs/linux/man/1-mount/">mount</a>(1)</b> Mount a layer or container</p>

<p><b>containers-storage mounted(1)</b> Check if a file system is mounted</p>

<p><b>containers-storage set-container-data(1)</b> Set data that is attached to a container</p>

<p><b>containers-storage set-image-data(1)</b> Set data that is attached to an image</p>

<p><b>containers-storage set-metadata(1)</b> Set layer, image, or container metadata</p>

<p><b>containers-storage set-names(1)</b> Set layer, image, or container name or names</p>

<p><b>containers-storage shutdown(1)</b> Shut down graph driver</p>

<p><b>containers-storage <a href="/docs/linux/man/1-status/">status</a>(1)</b> Check on graph driver status</p>

<p><b>containers-storage unmount(1)</b> Unmount a layer or container</p>

<p><b>containers-storage <a href="/docs/linux/man/1-unshare/">unshare</a>(1)</b> Run a command in a user namespace</p>

<p><b>containers-storage version(1)</b> Return containers-storage version information</p>

<p><b>containers-storage wipe(1)</b> Wipe all layers, images, and containers</p>
 <h2>OPTIONS</h2>
<p><b>--help</b></p>

<p>Print the list of available sub-commands. When a sub-command is specified, provide information about that command.</p>

<p><b>--debug, -D</b></p>

<p>Increases the amount of debugging information which is printed.</p>

<p><b>--graph, -g=/var/lib/containers/storage</b></p>

<p>Overrides the root of the storage tree, used for storing layer contents and information about layers, images, and containers.</p>

<p><b>--run, -R=/run/containers/storage</b></p>

<p>Overrides the root of the runtime state tree, currently used mainly for noting the location where a given layer is mounted (see <b>containers-storage mount</b>) so that it can be unmounted by path name as an alternative to unmounting by ID or name.</p>

<p><b>--storage-driver, -s</b></p>

<p>Specifies which storage driver to use. If not set, but <i>$STORAGE_DRIVER</i> is set in the environment, its value is used. If the storage tree has previously been initialized, neither needs to be provided. If the tree has not previously been initialized and neither is set, a hard-coded default is selected.</p>

<p><b>--storage-opt=[]</b></p>

<p>Set options which will be passed to the storage driver. If not set, but <i>$STORAGE_OPTS</i> is set in the environment, its value is treated as a comma-separated list and used instead. If the storage tree has previously been initialized, these need not be provided.</p>

<p><b>--unshare, -U</b></p>

<p>When started by a non-root user, run inside of a new user namespace configured using the system's default ID mappings for the non-root user.</p>
 <h2>ENVIRONMENT OVERRIDES</h2>
<p><b>CONTAINERS_STORAGE_CONF</b></p>

<p>If set will use the configuration file path provided in <i>$CONTAINERS_STORAGE_CONF</i> instead of the default <b>/etc/containers/storage.conf</b>.</p>
 <h2>EXAMPLES</h2>
<pre>containers-storage layers -t
</pre>
 <h2>BUGS</h2>
<p>This is still a work in progress, so some functionality may not yet be implemented, and some will be removed if it is found to be unnecessary. That said, if anything isn't working correctly, please report it to the project's issue tracker ⟨https://github.com/containers/storage/issues⟩.</p>
 <h2>FOOTNOTES</h2>
<p>The Containers Storage project is committed to inclusivity, a core value of open source. The <b>master</b> and <b>slave</b> mount propagation terminology is used in this repository. This language is problematic and divisive, and should be changed. However, these terms are currently used within the Linux kernel and must be used as-is at this time. When the kernel maintainers rectify this usage, Containers Storage will follow suit immediately.</p>
