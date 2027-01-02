---
title: "mkcomposefs(1)"
name: "mkcomposefs"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkcomposefs/"
description: "mkcomposefs – create a composefs filesystem image"
---

<p>mkcomposefs – create a composefs filesystem image</p>

 <h2>SYNOPSIS</h2>
<pre><code>mkcomposefs SOURCE IMAGE</code></pre><h2>DESCRIPTION</h2>
<p>The composefs project uses EROFS image file to store metadata, and one or more separate directories containing content-addressed backing data for regular files.</p>

<p><b>mkcomposefs</b> constructs the mountable &quot;composefs image&quot; using the source as input. It can also create the backing store directory. Typically the source is a directory, but with <i>--from-file</i> it can also be a file.</p>

 <h2>OPTIONS</h2>
<p>The provided <i>SOURCEDIR</i> argument must be a directory and its entire contents will be read recursively. The provided <i>IMAGE</i> argument will be a mountable composefs image.</p>

<p><b>mkcomposefs</b> accepts the following options:</p>
<dl> 
<dt><b>--digest-store</b>=<i>PATH</i></dt> 
<dd>This path will become a composefs &quot;object store&quot;. Regular files larger than 64 bytes in the <i>SOURCEDIR</i> will be copied (reflinked if possible) into this target directory, named after their fsverity digest. Small files will be inlined into the image metadata. If possible, the added files will have fs-verity enabled. <p>This directory should be passed to the basedir option when you mount the image.</p>  </dd> 
<dt><b>--print-digest</b></dt> 
<dd>Print the fsverity digest of the composefs metadata file.  </dd> 
<dt><b>--print-digest-only</b></dt> 
<dd>Print the fsverity digest of the composefs metadata file, but don't write the image. If this is passed, the <i>IMAGE</i> argument should be left out.  </dd> 
<dt><b>--use-epoch</b></dt> 
<dd>Use a zero time (unix epoch) as the modification time for all files.  </dd> 
<dt><b>--skip-devices</b></dt> 
<dd>Don't add device nodes to the image.  </dd> 
<dt><b>--skip-xattrs</b></dt> 
<dd>Don't add xattrs to files in the image.  </dd> 
<dt><b>--user-xattrs</b></dt> 
<dd>Only add xattrs with the &quot;user.&quot; prefix to files in the image.  </dd> 
<dt><b>--from-file</b></dt> 
<dd>The source is a file in the <b>composefs-dump(5)</b> format. If the specified file is &quot;-&quot;, the data is read from stdin.  </dd> 
<dt><b>--version</b></dt> 
<dd>The base version to use for the image format.  </dd> 
<dt><b>--max-version</b></dt> 
<dd>If this specifies a version higher than --version, then the actual image format version used will be adjusted upwards if that is beneficial for the image, up to the max version.  </dd> 
<dt><b>--threads</b>=<i>count</i></dt> 
<dd>Number of threads to be used to calculate the file digests and copy. Default thread count is the number of processors when <i>--threads</i> is not specified.   </dd>
</dl> <h2>FORMAT VERSIONING</h2>
<p>Composefs images are binary reproduceable, meaning that for a given input the result is always the same, giving the same digest of the image. This is important as the digest is used to validate the image, even if the image was re-created rather than transferred as is. However, sometimes the format needs to be changed, such as for example when a new type of file is introduced or a bug is fixed. This is handled by introducing a format version.</p>

<p>Specifying the version is done with two options, the base version (--version) and the max version (--max-version). When building an image, mkcomposefs tries to keep the image format as low as possible, but if some particular requested feature is not available with the base feature, but is accessible in the max version then the version used will be increased. This allows us to introduce new features and fix bugs in a later version and migrate to that using max versions, but still keeping the digests identical for unaffected images.</p>

<p>If you need 100% binary reproducibility over time, specify the same version and a max version each time.</p>

<p>Format version history:</p>
<ul> <li>0 - Initial version</li> <li>1 - Supports overlay whiteout files in the image (added in 1.0.3)  </li>
</ul>
<p>The default if no version arguments are specified is version 0 and max version 1.</p>

 <h2>SANDBOXING RECOMMENDATIONS</h2>
<p>This tool essentially just processes an input directory or text file and writes a file. It does not require any privileges at all. If you are invoking this as part of an otherwise privileged process (such as a container runtime) we recommend dropping privileges before invoking <b>mkcomposefs</b>.</p>

<p>Especially if you are using <b>--from-file</b>, you can run this as an unprivileged uid that has no writable filesystem access at all except to a passed file descriptor. For example, you can pass a writable file descriptor for the desired target file as fd 3, and run <b>mkcomposefs --from-file - /proc/self/fd/3</b> to effectively use <b>mkcomposefs</b> as part of a pipeline.</p>

<p>An example simple sandboxing starting from root is <b>setpriv --nnp --reuid nobody -- mkcomposefs ...</b>. Another is to use <b>systemd-run -P DynamicUser=yes -P ProtectSystem=strict</b>. Yet another (especially if your code is already part of a container runtime) is to use that runtime's existing functionality (seccomp, unsharing user namespace, mounting a restricted subset of the rootfs, etc.</p>

 <h2>SEE ALSO</h2>
<p><b>composefs-info(1)</b>, <b>mount.composefs(1)</b>, <b>composefs-dump(5)</b></p>

<p>composefs upstream ⟨https://github.com/containers/composefs⟩</p>
