---
title: "containers-storage-import-layer(1)"
name: "containers-storage-import-layer"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-import-layer/"
description: "containers-storage-import-layer – Import files to a new layer"
---

<p>containers-storage-import-layer – Import files to a new layer</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage import-layer [options [...]] [parentLayerNameOrID]</code></pre><h2>DESCRIPTION</h2>
<p>This subcommand is a combination of <i>containers-storage create-layer</i> and <i>containers-storage apply-diff</i>.</p>

<p>When a layer is first created with <i>containers-storage create-layer</i>, it contains no changes relative to its parent layer. The layer can either be mounted read-write and its contents modified directly, or contents can be added (or removed) by applying a layer diff by running <i>containers-storage apply-diff</i>.</p>
 <h2>OPTIONS</h2>
<p><b>-n</b> <i>name</i></p>

<p>Sets an optional name for the layer. If a name is already in use, an error is returned.</p>

<p><b>-i | --id</b> <i>ID</i></p>

<p>Sets the ID for the layer. If none is specified, one is generated.</p>

<p><b>-f | --file</b> <i>filename</i></p>

<p>Specifies the name of a file from which the diff should be read. If this option is not used, the diff is read from standard input.</p>

<p><b>-l | --label</b> <i>mount-label</i></p>

<p>Sets the label which should be assigned as an SELinux context when mounting the layer.</p>

<p><b>-r | --readonly</b></p>

<p>Mark the layer as readonly.</p>

<p><b>-j | --json</b></p>

<p>Prefer JSON output.</p>

<p><b>--uidmap</b></p>

<p>UID map specified in the format expected by <i>subuid</i>. It cannot be specified simultaneously with <i>--hostuidmap</i>.</p>

<p><b>--gidmap</b></p>

<p>GID map specified in the format expected by <i>subgid</i>. It cannot be specified simultaneously with <i>--hostuidmap</i>.</p>

<p><b>--hostuidmap</b></p>

<p>Force host UID map. It cannot be specified simultaneously with neither <i>--uidmap</i> nor <i>--subuidmap</i>.</p>

<p><b>--hostgidmap</b></p>

<p>Force host GID map. It cannot be specified simultaneously with neither <i>--gidmap</i> nor <i>--subgidmap</i>.</p>

<p><b>--subuidmap</b> <i>username</i></p>

<p>Create UID map for username using the data from /etc/subuid. It cannot be specified simultaneously with <i>--hostuidmap</i>.</p>

<p><b>--subgidmap</b> <i>group-name</i></p>

<p>Create GID map for group-name using the data from /etc/subgid. It cannot be specified simultaneously with <i>--hostuidmap</i>.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage import-layer -f 71841c97e320d6cde.tar.gz -n new-layer somelayer
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-create-layer(1) containers-storage-apply-diff(1)</p>
