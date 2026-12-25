---
title: "btrfs-check(8)"
name: "btrfs-check"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-check/"
description: "btrfs-check – check or repair a btrfs filesystem"
---

<p>btrfs-check – check or repair a btrfs filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs check [options] &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The filesystem checker is used to verify structural integrity of a filesystem and attempt to repair it if requested. It is recommended to unmount the filesystem prior to running the check, but it is possible to start checking a mounted filesystem (see --force).</p>
<p>By default, <b>btrfs check</b> will not modify the device but you can reaffirm that by the option <i>--readonly</i>.</p>
<p><b>btrfsck</b> is an alias of <b>btrfs check</b> command and is now deprecated.</p>
<p><b>Note:</b></p> <p>Even though the filesystem checker requires a device argument, it scans for all devices belonging to the same filesystem, thus it should not cause a difference using different devices of the same filesystem. Furthermore <a href="/docs/linux/man/8-btrfs-check/">btrfs-check</a>(8) &lt;&gt; will automatically choose the good mirror, thus as long as there is a good copy for metadata, it will not report such case as an error.</p><p><b>Warning:</b></p> <p>Do not use <i>--repair</i> unless you are advised to do so by a developer or an experienced user, and then only after having accepted that no <i>fsck</i> successfully repair all types of filesystem corruption. E.g. some other software or hardware bugs can fatally damage a volume.</p><p>The structural integrity check verifies if internal filesystem objects or data structures satisfy the constraints, point to the right objects or are correctly connected together.</p>
<p>There are several cross checks that can detect wrong reference counts of shared extents, backreferences, missing extents of inodes, directory and inode connectivity etc.</p>
<p>The amount of memory required can be high, depending on the size of the filesystem, similarly the run time. Check the modes that can also affect that.</p> <h2>SAFE OR ADVISORY OPTIONS</h2> <dl> 
<dt><b>-b|--backup</b></dt> 
<dd>use the first valid set of backup roots stored in the superblock <p>This can be combined with <i>--super</i> if some of the superblocks are damaged.</p> </dd>
</dl><dl> 
<dt><b>--check-data-csum</b></dt> 
<dd>verify checksums of data blocks <p>This expects that the filesystem is otherwise OK, and is basically an offline <i>scrub</i> that does not repair data from spare copies.</p> </dd> 
<dt><b>--skip-qgroup-accounting</b></dt> 
<dd>skip verification of qgroup referenced/exclusive accounting. <p>Qgroup status, info and relation items are still loaded from the quota tree. This option cannot be used with <i>--repair</i> or <i>--qgroup-report</i>.</p> <p>This can significantly reduce runtime on filesystems with many snapshots or reflinked files, as full qgroup accounting verification can require extensive backref walks.</p> </dd> 
<dt><b>--chunk-root</b><i> &lt;bytenr&gt;</i></dt> 
<dd>use the given offset <i>bytenr</i> for the chunk tree root</dd>
</dl><dl> 
<dt><b>-E|--subvol-extents &lt;subvolid&gt;</b></dt> 
<dd>show extent state for the given subvolume</dd>
</dl><dl> 
<dt><b>--mode</b><i> &lt;MODE&gt;</i></dt> 
<dd>select mode of operation regarding memory and IO <p>The <i>MODE</i> can be one of:</p> </dd>
</dl> <dl> 
<dt><b>original</b></dt> 
<dd>The metadata are read into memory and verified, thus the requirements are high on large filesystems and can even lead to out-of-memory conditions. The possible workaround is to export the block device over network to a machine with enough memory.</dd> 
<dt><b>lowmem</b></dt> 
<dd>This mode is supposed to address the high memory consumption at the cost of increased IO when it needs to re-read blocks. This may increase run time.</dd>
</dl>
<dl> 
<dt><b>-p|--progress</b></dt> 
<dd>indicate progress at various checking phases</dd> 
<dt><b>-Q|--qgroup-report</b></dt> 
<dd>verify qgroup accounting and compare against filesystem accounting</dd> 
<dt><b>-r|--tree-root &lt;bytenr&gt;</b></dt> 
<dd>use the given offset 'bytenr' for the tree root</dd>
</dl><dl> 
<dt><b>--readonly</b></dt> 
<dd>(default) run in read-only mode, this option exists to calm potential panic when users are going to run the checker</dd>
</dl><dl> 
<dt><b>-s|--super &lt;N&gt;</b></dt> 
<dd>use Nth superblock copy, valid values are 0, 1 or 2 if the respective superblock offset is within the device size <p>This can be used to use a different starting point if some of the primary superblock is damaged.</p> </dd>
</dl><h2>DANGEROUS OPTIONS</h2> <dl> 
<dt><b>--repair</b></dt> 
<dd>enable the repair mode and attempt to fix problems where possible <p><b>Note:</b></p> </dd>
</dl> <p>There's a warning and 10 second delay when this option is run without <i>--force</i> to give users a chance to think twice before running repair, the warnings in documentation have shown to be insufficient.</p><p><b>Note:</b></p> <p>Please finish/cancel the running replace/balance before using this command.</p><dl> 
<dt><b>--init-csum-tree</b></dt> 
<dd>create a new checksum tree and recalculate checksums in all files <p><b>Warning:</b></p> </dd>
</dl> <p>Do not blindly use this option to fix checksum mismatch problems.</p><dl> 
<dt><b>--init-extent-tree</b></dt> 
<dd>build the extent tree from scratch <p><b>Warning:</b></p> </dd>
</dl> <p>Do not use unless you know what you're doing.</p><dl> 
<dt><b>--force</b></dt> 
<dd>allow work on a mounted filesystem and skip mount checks. Note that this should work fine on a quiescent or read-only mounted filesystem but may crash if the device is changed externally, e.g. by the kernel module. <p><b>Note:</b></p> </dd>
</dl> <p>It is possible to run with --repair but on a mounted filesystem that will most likely lead to a corruption unless the filesystem is in a quiescent state which may not be possible to guarantee.</p><p>This option also skips the delay and warning in the repair mode (see <i>--repair</i>).</p><h2>DEPRECATED OR REMOVED OPTIONS</h2> <dl> 
<dt><b>--clear-space-cache v1|v2</b></dt> 
<dd>completely remove the free space cache of the given version <p>See also the <i>clear_cache</i> mount option.</p> <p><b>Warning:</b></p> </dd>
</dl> <p>This option is deprecated, please use <i>btrfs rescue clear-space-cache</i> instead, this option would be removed in the future eventually.</p><h2>EXIT STATUS</h2>
<p><b>btrfs check</b> returns a zero exit status if it succeeds. Non zero is returned in case of failure.</p> <h2>AVAILABILITY</h2>
<p><b>btrfs</b> is part of btrfs-progs. Please refer to the documentation at &lt;https://btrfs.readthedocs.io&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-scrub/">btrfs-scrub</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-rescue/">btrfs-rescue</a>(8) &lt;&gt;</p>
