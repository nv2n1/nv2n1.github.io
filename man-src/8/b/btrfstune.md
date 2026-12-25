---
title: "btrfstune(8)"
name: "btrfstune"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfstune/"
description: "btrfstune – tune various filesystem parameters"
---

<p>btrfstune – tune various filesystem parameters</p> <h2>SYNOPSIS</h2>
<pre><code>btrfstune [options] &lt;device&gt; [&lt;device&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p><b>btrfstune</b> can be used to enable, disable, or set various filesystem parameters. The filesystem must be unmounted.</p>
<p>The common use case is to enable features that were not enabled at mkfs time. Please make sure that you have kernel support for the features. You can find a complete list of features and kernel version of their introduction at Feature by version &lt;&gt; page. Also, the manual page <a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt; contains more details about the features.</p>
<p>Some of the features could be also enabled on a mounted filesystem by other means. Please refer to the <i>FILESYSTEM FEATURES</i> in <a href="/docs/linux/man/5-btrfs/">btrfs</a>(5) &lt;&gt;.</p>
<p><b>Note:</b></p> <p><b>btrfstune</b> requires the target filesystem to have no running replace nor balance. Please finish/cancel the running replace/balance before using <b>btrfstune</b>.</p><h2>OPTIONS</h2> <dl> 
<dt><b>--convert-to-block-group-tree</b></dt> 
<dd>(since kernel 6.1) <p>Convert portions of extent tree that tracks block groups to a separate block group tree. This greatly reduces mount time. Can be also enabled at mkfs time.</p> </dd> 
<dt><b>--convert-from-block-group-tree</b></dt> 
<dd>(since kernel 6.1) <p>Convert block groups tracked in standalone block group tree back to extent tree and remove <i>block-group-tree</i> feature bit from the filesystem.</p> </dd> 
<dt><b>--convert-to-free-space-tree</b></dt> 
<dd>(since kernel 4.5) <p>Convert to free-space-tree feature (v2 of space cache).</p> </dd> 
<dt><b>--enable-simple-quota</b></dt> 
<dd>(since kernel 6.7) <p>Enable simple quota accounting (<i>squota</i> mkfs feature). This is an alternative to qgroups with a smaller performance impact but no notion of shared vs. exclusive usage.</p> </dd> 
<dt><b>--remove-simple-quota</b></dt> 
<dd>Remove simple quota accounting related structures.</dd> 
<dt><b>-f</b></dt> 
<dd>Allow dangerous changes, e.g. clear the seeding flag or change fsid. Make sure that you are aware of the dangers.</dd> 
<dt><b>-m</b></dt> 
<dd>(since kernel: 5.0) <p>change fsid stored as <i>metadata_uuid</i> to a randomly generated UUID, see also <i>-U</i></p> </dd>
</dl><dl> 
<dt><b>-M</b><i> &lt;UUID&gt;</i></dt> 
<dd>(since kernel: 5.0) <p>change fsid stored as <i>metadata_uuid</i> to a given UUID, see also <i>-U</i></p> <p>The metadata_uuid is stored only in the superblock and is a backward incompatible change. The fsid in metadata blocks remains unchanged and is not overwritten, thus the whole operation is significantly faster than <i>-U</i>.</p> <p>The new metadata_uuid can be used for mount by UUID and is also used to identify devices of a multi-device filesystem.</p> </dd> 
<dt><b>-n</b></dt> 
<dd>(since kernel: 3.14) <p>Enable no-holes feature (more efficient representation of file holes), enabled by mkfs feature <i>no-holes</i>.</p> </dd> 
<dt><b>-r</b></dt> 
<dd>(since kernel: 3.7) <p>Enable extended inode refs (hardlink limit per file in a directory is 65536), enabled by mkfs feature <i>extref</i>.</p> </dd> 
<dt><b>-S</b><i> &lt;0|1&gt;</i></dt> 
<dd>Enable seeding on a given device. Value 1 will enable seeding, 0 will disable it. A seeding filesystem is forced to be mounted read-only. A new device can be added to the filesystem and will capture all writes keeping the seeding device intact. See also section SEEDING DEVICE &lt;#man-btrfs5-seeding-device&gt; in <a href="/docs/linux/man/5-btrfs/">btrfs</a>(5) &lt;&gt;. <p><b>Warning:</b></p> </dd>
</dl> <p>Clearing the seeding flag on a device may be dangerous. If a previously-seeding device is changed, all filesystems that used that device will become unmountable. Setting the seeding flag back will not fix that.</p><p>A valid usecase is <i>seeding device as a base image</i>. Clear the seeding flag, update the filesystem and make it seeding again, provided that it's OK to throw away all filesystems built on top of the previous base.</p>
<dl> 
<dt><b>-u</b></dt> 
<dd>Change fsid to a randomly generated UUID or continue previous fsid change operation in case it was interrupted.</dd> 
<dt><b>-U</b><i> &lt;UUID&gt;</i></dt> 
<dd>Change fsid to <i>UUID</i> in all metadata blocks. <p>The <i>UUID</i> should be a 36 bytes string in <a href="/docs/linux/man/3-printf/">printf</a>(3) &lt;https://man7.org/linux/man-pages/man3/printf.3.html&gt; format <b>%08x-%04x-%04x-%04x-%012x</b>. If there is a previous unfinished fsid change, it will continue only if the <i>UUID</i> matches the unfinished one or if you use the option <i>-u</i>.</p> <p>All metadata blocks are rewritten, this may take some time, but the final filesystem compatibility is unaffected, unlike <i>-M</i>.</p> <p><b>Warning:</b></p> </dd>
</dl> <p>Cancelling or interrupting a UUID change operation will make the filesystem temporarily unmountable. To fix it, rerun <b>btrfstune -u</b> and let it complete.</p><dl> 
<dt><b>-x</b></dt> 
<dd>(since kernel: 3.10) <p>Enable skinny metadata extent refs (more efficient representation of extents), enabled by mkfs feature <i>skinny-metadata</i>.</p> <p>All newly created extents will use the new representation. To completely switch the entire filesystem, run a full balance of the metadata. Please refer to <a href="/docs/linux/man/8-btrfs-balance/">btrfs-balance</a>(8) &lt;&gt;.</p> </dd> 
<dt><b>--version</b></dt> 
<dd>Print the <b>btrfstune</b> version, builtin features and exit.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>btrfstune</b> returns 0 if no error happened, 1 otherwise.</p> <h2>COMPATIBILITY NOTE</h2>
<p>This deprecated tool exists for historical reasons but is still in use today. Its functionality will be merged to the main tool, at which time <b>btrfstune</b> will be declared obsolete and scheduled for removal.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-btrfs/">btrfs</a>(5) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-balance/">btrfs-balance</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;</p>
