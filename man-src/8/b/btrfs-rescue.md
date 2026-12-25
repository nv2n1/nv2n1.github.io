---
title: "btrfs-rescue(8)"
name: "btrfs-rescue"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-rescue/"
description: "btrfs-rescue – recover a damaged btrfs filesystem"
---

<p>btrfs-rescue – recover a damaged btrfs filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs rescue &lt;subcommand&gt; &lt;args&gt;</code></pre><h2>DESCRIPTION</h2>
<p>A set of commands that are targeting to fix a specific problem and may not suitable for :doc`btrfs-check`.</p>
<p><b>Note:</b></p> <p>All the subcommands cannot handle an ongoing replace/balance, please finish/cancel the replace/balance before using this command.</p><h2>SUBCOMMAND</h2> <dl> 
<dt><b>chunk-recover [options] &lt;device&gt;</b></dt> 
<dd>Recover the chunk tree by scanning the devices <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-y</b></dt> 
<dd>assume an answer of <i>yes</i> to all questions.</dd> 
<dt><b>-h</b></dt> 
<dd>help.</dd> 
<dt><b>-v</b></dt> 
<dd>(deprecated) alias for global <i>-v</i> option</dd>
</dl>
<p><b>Note:</b></p> <p>Since <b>chunk-recover</b> will scan the whole device, it will be very slow especially if executed on a large device.</p><dl> 
<dt><b>fix-device-size &lt;device&gt;</b></dt> 
<dd>Fix device size and super block total bytes values that do not match. <p>Kernel 4.11 starts to check the device size more strictly and this might mismatch the stored value of total bytes. See the exact error message below. Newer kernel will refuse to mount the filesystem where the values do not match. This error is not fatal and can be fixed. This command will fix the device size values if possible.</p> </dd>
</dl> 
<pre>BTRFS error (device sdb): super_total_bytes 92017859088384 mismatch with fs_devices total_rw_bytes 92017859094528
</pre>
<p>The mismatch may also exhibit as a kernel warning:</p> 
<pre>WARNING: CPU: 3 PID: 439 at fs/btrfs/ctree.h:1559 btrfs_update_device+0x1c5/0x1d0 [btrfs]
</pre>
<dl> 
<dt><b>fix-data-checksum &lt;device&gt;</b></dt> 
<dd>Selectively fix data checksum mismatch. <p>There is a long existing problem that if a user space program is doing direct IO and modifies the buffer before the write back finished, it can lead to data checksum mismatches.</p> <p>This problem is known but not fixed until upstream release v6.15 (backported to older kernels). So it's possible to hit false data checksum mismatch for any long running btrfs.</p> <p>In that case this program can be utilized to repair such problem.</p> <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-r|--readonly</b></dt> 
<dd>readonly mode, only scan for and report data checksum mismatches, do not repair</dd> 
<dt><b>-i|--interactive</b></dt> 
<dd>interactive mode, ask for how to repair, ignore the errors by default</dd> 
<dt><b>-m|--mirror &lt;num&gt;</b></dt> 
<dd>use specified mirror to update the checksum item for all corrupted blocks. <p>The value must be &gt;= 1, and if the corrupted block has fewer mirrors than the value, the mirror number will be <b>num % (num_mirrors + 1)</b>.</p> </dd>
</dl>
<dl> 
<dt><b>clear-ino-cache &lt;device&gt;</b></dt> 
<dd>Remove leftover items pertaining to the deprecated <i>inode number cache</i> feature. <p>The feature enabled by mount option <i>inode_cache</i> has been completely removed in 5.11 kernel.</p> </dd> 
<dt><b>clear-space-cache &lt;v1|v2&gt; &lt;device&gt;</b></dt> 
<dd>Completely remove the on-disk data of free space cache of given version. <p>Especially for v1 free space cache, <i>clear_cache</i> mount option would only remove the cache for updated block groups, the remaining would not be removed. Thus this command is provided to manually clear the free space cache.</p> </dd>
</dl><dl> 
<dt><b>clear-uuid-tree &lt;device&gt;</b></dt> 
<dd>Clear the UUID tree, so that kernel can regenerate it at next read-write mount. <p>Since kernel v4.16 there are more sanity check performed, and sometimes non-critical trees like UUID tree can cause problems and reject the mount. In such case, clearing UUID tree may make the filesystem to be mountable again without much risk as it's built from other trees. See also mount option rescan_uuid_tree (in btrfs-man5) &lt;btrfs-man5//#mount-option-rescan-uuid-tree&gt;.</p> </dd> 
<dt><b>super-recover [options] &lt;device&gt;</b></dt> 
<dd>Recover bad superblocks from good copies. <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-y</b></dt> 
<dd>assume an answer of <i>yes</i> to all questions.</dd> 
<dt><b>-v</b></dt> 
<dd>(deprecated) alias for global <i>-v</i> option</dd>
</dl>
<dl> 
<dt><b>zero-log &lt;device&gt;</b></dt> 
<dd>Clear the filesystem log tree. <p>This command will clear the filesystem log tree. This may fix a specific set of problem when the filesystem mount fails during log replay. See below for sample stack traces that may show up in system log.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Clearing the log may lead to loss of changes that were made since the last transaction commit. This may be up to 30 seconds (default commit period) or less if the commit was implied by other filesystem activity.</p><p>One can determine whether <b>zero-log</b> is needed according to the kernel backtrace:</p> 
<pre>? replay_one_dir_item+0xb5/0xb5 [btrfs]
? walk_log_tree+0x9c/0x19d [btrfs]
? btrfs_read_fs_root_no_radix+0x169/0x1a1 [btrfs]
? btrfs_recover_log_trees+0x195/0x29c [btrfs]
? replay_one_dir_item+0xb5/0xb5 [btrfs]
? btree_read_extent_buffer_pages+0x76/0xbc [btrfs]
? open_ctree+0xff6/0x132c [btrfs]
</pre>
<p>If the errors are like above, then <b>zero-log</b> should be used to clear the log and the filesystem may be mounted normally again. The keywords to look for are 'open_ctree' which says that it's during mount and function names that contain <i>replay</i>, <i>recover</i> or <i>log_tree</i>.</p><h2>EXIT STATUS</h2>
<p><b>btrfs rescue</b> returns a zero exit status if it succeeds. Non zero is returned in case of failure.</p> <h2>AVAILABILITY</h2>
<p><b>btrfs</b> is part of btrfs-progs. Please refer to the documentation at &lt;https://btrfs.readthedocs.io&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-btrfs-check/">btrfs-check</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-scrub/">btrfs-scrub</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;</p>
