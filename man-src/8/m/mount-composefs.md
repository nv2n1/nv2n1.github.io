---
title: "mount.composefs(8)"
name: "mount-composefs"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mount-composefs/"
description: "mount.composefs – mount a composefs filesystem image"
---

<p>mount.composefs – mount a composefs filesystem image</p>

 <h2>SYNOPSIS</h2>
<pre><code>mount.composefs [-o OPTIONS] IMAGE TARGETDIR</code></pre><h2>DESCRIPTION</h2>
<p>The composefs project uses EROFS image file to store metadata, and one or more separate directories containing content-addressed backing data for regular files.</p>

<p><b>mount.composefs</b> mounts such an EROFS file in combination with a given set of basedir at the specified location. It can be called directly, or as a mount helper by running <b>mount -t composefs ...</b>.</p>

 <h2>OPTIONS</h2>
<p>The provided <i>IMAGE</i> argument must be a valid composefs (EROFS) metadata image. The <i>TARGETDIR</i> will be used as a mount target.</p>

<p><b>mount.composefs</b> accepts the following colon-separated mount options when passed via the <b>-o OPTIONS</b> argument.</p>
<dl> 
<dt><b>basedir</b>=<i>PATH</i></dt> 
<dd>This path will be used to resolve non-empty file references stored in the composefs metadata image. A primary use case is to have this be the same path provided to <b>mkcomposefs --digest-store=PATH</b>. <p>Multiple paths can be specified, separated by <b>:</b>.</p>  </dd> 
<dt><b>digest</b>=<i>DIGEST</i></dt> 
<dd>The image file is validated to have the specified fs-verity digest before being used. This allows a chain of trust the ensures only the expected data is ever visible in the mount. <p>This option also implies <b>verity</b>.</p>  </dd> 
<dt><b>idmap</b>=<i>PATH</i></dt> 
<dd>Specify a path to a user namespace whose ID mapping should be used. The typical format for this type of path is <b>/proc/&lt;pid&gt;/ns/user</b>  </dd> 
<dt><b>verity</b></dt> 
<dd>If this is specified, all files in the <i>IMAGE</i> must specify an fs-verity digest, and all the files in the base dirs must have a matching fs-verity digest. <p>Note: This needs support for the overlayfs &quot;verity&quot; option in the kernel, which was added in 6.6rc1.</p>  </dd> 
<dt><b>ro</b></dt> 
<dd>Mounts the filesystem read-only. This is mainly useful when using <b>upperdir</b> as unlayered composefs images are naturally readonly.  </dd> 
<dt><b>rw</b></dt> 
<dd>Overrides a previous <b>ro</b> option  </dd> 
<dt><b>upperdir</b></dt> 
<dd>Specify an upper dir in the overlayfs mount that composefs uses. This allows a writable layer on top of the composefs image. See overlayfs docs for details.  </dd> 
<dt><b>workdir</b></dt> 
<dd>Specifies an overlayfs workdir to go with <b>upperdir</b>.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>composefs-info(1)</b>, <b>mount.composefs(1)</b></p>

<p>composefs upstream ⟨https://github.com/containers/composefs⟩</p>
