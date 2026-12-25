---
title: "btrfs(5)"
name: "btrfs"
section: "5"
letter: "b"
url: "/docs/linux/man/5-btrfs/"
description: "btrfs – topics about the BTRFS filesystem (mount options, supported file attributes and other)"
---

<p>btrfs – topics about the BTRFS filesystem (mount options, supported file attributes and other)</p> <h2>DESCRIPTION</h2>
<p>This document describes topics related to BTRFS that are not specific to the tools. Currently covers:</p> <dl> 
<dt>1.</dt> 
<dd>mount options</dd> 
<dt>2.</dt> 
<dd>filesystem features</dd> 
<dt>3.</dt> 
<dd>swapfile support</dd> 
<dt>4.</dt> 
<dd>checksum algorithms</dd> 
<dt>5.</dt> 
<dd>compression</dd> 
<dt>6.</dt> 
<dd>sysfs interface</dd> 
<dt>7.</dt> 
<dd>filesystem exclusive operations</dd> 
<dt>8.</dt> 
<dd>filesystem limits</dd> 
<dt>9.</dt> 
<dd>bootloader support</dd> 
<dt>10.</dt> 
<dd>file attributes</dd> 
<dt>11.</dt> 
<dd>zoned mode</dd> 
<dt>12.</dt> 
<dd>control device</dd> 
<dt>13.</dt> 
<dd>filesystems with multiple block group profiles</dd> 
<dt>14.</dt> 
<dd>seeding device</dd> 
<dt>15.</dt> 
<dd>RAID56 status and recommended practices</dd> 
<dt>16.</dt> 
<dd>glossary</dd> 
<dt>17.</dt> 
<dd>storage model, hardware considerations</dd>
</dl><h2>MOUNT OPTIONS</h2> <h3>BTRFS SPECIFIC MOUNT OPTIONS</h3>
<p>This section describes mount options specific to BTRFS. For the generic mount options please refer to <a href="/docs/linux/man/8-mount/">mount</a>(8) &lt;https://man7.org/linux/man-pages/man8/mount.8.html&gt; manual page and also see the section with BTRFS specifics below &lt;btrfs-man5//#mount-options-generic&gt;. The options are sorted alphabetically (discarding the <i>no</i> prefix).</p>
<p><b>Note:</b></p> <p>Most mount options apply to the whole filesystem and only options in the first mounted subvolume will take effect. This is due to lack of implementation and may change in the future. This means that (for example) you can't set per-subvolume <i>nodatacow</i>, <i>nodatasum</i>, or <i>compress</i> using mount options. This should eventually be fixed, but it has proved to be difficult to implement correctly within the Linux VFS framework.</p><p>Mount options are processed in order, only the last occurrence of an option takes effect and may disable other options due to constraints (see e.g. <i>nodatacow</i> and <i>compress</i>). The output of <b>mount</b> command shows which options have been applied.</p> <dl> 
<dt><b>acl, noacl</b></dt> 
<dd>(default: on) <p>Enable/disable support for POSIX Access Control Lists (ACLs). See the <a href="/docs/linux/man/5-acl/">acl</a>(5) &lt;https://man7.org/linux/man-pages/man5/acl.5.html&gt; manual page for more information about ACLs.</p> <p>The support for ACL is build-time configurable (BTRFS_FS_POSIX_ACL) and mount fails if <i>acl</i> is requested but the feature is not compiled in.</p> </dd>
</dl><dl> 
<dt><b>autodefrag, noautodefrag</b></dt> 
<dd>(since: 3.0, default: off) <p>Enable automatic file defragmentation. When enabled, small random writes into files (in a range of tens of kilobytes, currently it's 64KiB) are detected and queued up for the defragmentation process. May not be well suited for large database workloads.</p> <p>The read latency may increase due to reading the adjacent blocks that make up the range for defragmentation, successive write will merge the blocks in the new location.</p> <p><b>Warning:</b></p> </dd>
</dl> <p>Defragmenting with Linux kernel versions &lt; 3.9 or ≥ 3.14-rc2 as well as with Linux stable kernel versions ≥ 3.10.31, ≥ 3.12.12 or ≥ 3.13.4 will break up the reflinks of COW data (for example files copied with <b>cp --reflink</b>, snapshots or de-duplicated data). This may cause considerable increase of space usage depending on the broken up reflinks.</p><dl> 
<dt><b>barrier, nobarrier</b></dt> 
<dd>(default: on) <p>Ensure that all IO write operations make it through the device cache and are stored permanently when the filesystem is at its consistency checkpoint. This typically means that a flush command is sent to the device that will synchronize all pending data and ordinary metadata blocks, then writes the superblock and issues another flush.</p> <p>The write flushes incur a slight hit and also prevent the IO block scheduler to reorder requests in a more effective way. Disabling barriers gets rid of that penalty but will most certainly lead to a corrupted filesystem in case of a crash or power loss. The ordinary metadata blocks could be yet unwritten at the time the new superblock is stored permanently, expecting that the block pointers to metadata were stored permanently before.</p> <p>On a device with a volatile battery-backed write-back cache, the <i>nobarrier</i> option will not lead to filesystem corruption as the pending blocks are supposed to make it to the permanent storage.</p> </dd> 
<dt><b>clear_cache</b></dt> 
<dd>Force clearing and rebuilding of the free space cache if something has gone wrong. This option only takes effect on the first read-write mount. <p>For free space cache <i>v1</i>, this only clears (and, unless <i>nospace_cache</i> is used, rebuilds) the free space cache for block groups that are modified while the filesystem is mounted with that option. To actually clear an entire free space cache <i>v1</i>, see <b>btrfs check --clear-space-cache v1</b>.</p> <p>For free space cache <i>v2</i>, this clears the entire free space cache. To do so without requiring to mounting the filesystem, see <b>btrfs check --clear-space-cache v2</b>.</p> <p>See also: <i>space_cache</i>.</p> </dd> 
<dt><b>commit=&lt;seconds&gt;</b></dt> 
<dd>(since: 3.12, default: 30) <p>Set the interval of periodic transaction commit when data are synchronized to permanent storage. Higher interval values lead to larger amount of unwritten data to accumulate in memory, which has obvious consequences when the system crashes. The upper bound is not forced, but a warning is printed if it's more than 300 seconds (5 minutes). Use with care.</p> <p>The periodic commit is not the only mechanism to do the transaction commit, this can also happen by explicit <b>sync</b> or indirectly by other commands that affect the global filesystem state or internal kernel mechanisms that flush based on various thresholds or policies (e.g. cgroups).</p> </dd> 
<dt><b>compress, compress=&lt;type[:level]&gt;, compress-force, compress-force=&lt;type[:level]&gt;</b></dt> 
<dd>(default: off, level support since: 5.1) <p>Control BTRFS file data compression. Type may be specified as <i>zlib</i>, <i>lzo</i>, <i>zstd</i> or <i>no</i> (for no compression, used for remounting). If no type is specified, <i>zlib</i> is used. If <i>compress-force</i> is specified, then compression will always be attempted, but the data may end up uncompressed if the compression would make them larger.</p> <p>Both <i>zlib</i> and <i>zstd</i> (since version 5.1) expose the compression level as a tunable knob with higher levels trading speed and memory (<i>zstd</i>) for higher compression ratios. This can be set by appending a colon and the desired level. ZLIB accepts the range [1, 9] and ZSTD accepts [1, 15]. If no level is set, both currently use a default level of 3. The value 0 is an alias for the default level.</p> <p>Otherwise some simple heuristics are applied to detect an incompressible file. If the first blocks written to a file are not compressible, the whole file is permanently marked to skip compression. As this is too simple, the <i>compress-force</i> is a workaround that will compress most of the files at the cost of some wasted CPU cycles on failed attempts. Since kernel 4.15, a set of heuristic algorithms have been improved by using frequency sampling, repeated pattern detection and Shannon entropy calculation to avoid that.</p> <p><b>Note:</b></p> </dd>
</dl> <p>If compression is enabled, <i>nodatacow</i> and <i>nodatasum</i> are disabled.</p><dl> 
<dt><b>datacow, nodatacow</b></dt> 
<dd>(default: on) <p>Enable data copy-on-write for newly created files. <i>Nodatacow</i> implies <i>nodatasum</i>, and disables <i>compression</i>. All files created under <i>nodatacow</i> are also set the NOCOW file attribute (see <a href="/docs/linux/man/1-chattr/">chattr</a>(1) &lt;https://man7.org/linux/man-pages/man1/chattr.1.html&gt;).</p> <p><b>Note:</b></p> </dd>
</dl> <p>If <i>nodatacow</i> or <i>nodatasum</i> are enabled, compression is disabled.</p><p>Updates in-place improve performance for workloads that do frequent overwrites, at the cost of potential partial writes, in case the write is interrupted (system crash, device failure).</p>
<dl> 
<dt><b>datasum, nodatasum</b></dt> 
<dd>(default: on) <p>Enable data checksumming for newly created files. <i>Datasum</i> implies <i>datacow</i>, i.e. the normal mode of operation. All files created under <i>nodatasum</i> inherit the &quot;no checksums&quot; property, however there's no corresponding file attribute (see <a href="/docs/linux/man/1-chattr/">chattr</a>(1) &lt;https://man7.org/linux/man-pages/man1/chattr.1.html&gt;).</p> <p><b>Note:</b></p> </dd>
</dl> <p>If <i>nodatacow</i> or <i>nodatasum</i> are enabled, compression is disabled.</p><p>There is a slight performance gain when checksums are turned off, the corresponding metadata blocks holding the checksums do not need to updated. The cost of checksumming of the blocks in memory is much lower than the IO, modern CPUs feature hardware support of the checksumming algorithm.</p><dl> 
<dt><b>degraded</b></dt> 
<dd>(default: off) <p>Allow mounts with fewer devices than the RAID profile constraints require. A read-write mount (or remount) may fail when there are too many devices missing, for example if a stripe member is completely missing from RAID0.</p> <p>Since 4.14, the constraint checks have been improved and are verified on the chunk level, not at the device level. This allows degraded mounts of filesystems with mixed RAID profiles for data and metadata, even if the device number constraints would not be satisfied for some of the profiles.</p> <p>Example: metadata -- raid1, data -- single, devices -- <b>/dev/sda</b>, <b>/dev/sdb</b></p> <p>Suppose the data are completely stored on <i>sda</i>, then missing <i>sdb</i> will not prevent the mount, even if 1 missing device would normally prevent (any) <i>single</i> profile to mount. In case some of the data chunks are stored on <i>sdb</i>, then the constraint of single/data is not satisfied and the filesystem cannot be mounted.</p> </dd>
</dl><dl> 
<dt><b>device=&lt;devicepath&gt;</b></dt> 
<dd>Specify a path to a device that will be scanned for BTRFS filesystem during mount. This is usually done automatically by a device manager (like udev) or using the <b>btrfs device scan</b> command (e.g. run from the initial ramdisk). In cases where this is not possible the <i>device</i> mount option can help. <p><b>Note:</b></p> </dd>
</dl> <p>Booting e.g. a RAID1 system may fail even if all filesystem's <i>device</i> paths are provided as the actual device nodes may not be discovered by the system at that point.</p><dl> 
<dt><b>discard, discard=sync, discard=async, nodiscard</b></dt> 
<dd>(default: async when devices support it since 6.2, async support since: 5.6) <p>Enable discarding of freed file blocks. This is useful for SSD/NVMe devices, thinly provisioned LUNs, or virtual machine images; however, every storage layer must support discard for it to work.</p> <p>In the synchronous mode (<i>sync</i> or without option value), lack of asynchronous queued TRIM on the backing device TRIM can severely degrade performance, because a synchronous TRIM operation will be attempted instead. Queued TRIM requires SATA devices with chipsets revision newer than 3.1 and devices.</p> <p>The asynchronous mode (<i>async</i>) gathers extents in larger chunks before sending them to the devices for TRIM. The overhead and performance impact should be negligible compared to the previous mode and it's supposed to be the preferred mode if needed.</p> <p>If it is not necessary to immediately discard freed blocks, then the <b>fstrim</b> tool can be used to discard all free blocks in a batch. Scheduling a TRIM during a period of low system activity will prevent latent interference with the performance of other operations. Also, a device may ignore the TRIM command if the range is too small, so running a batch discard has a greater probability of actually discarding the blocks.</p> </dd> 
<dt><b>enospc_debug, noenospc_debug</b></dt> 
<dd>(default: off) <p>Enable verbose output for some ENOSPC conditions. It's safe to use but can be noisy if the system reaches near-full state.</p> </dd> 
<dt><b>fatal_errors=&lt;action&gt;</b></dt> 
<dd>(since: 3.4, default: bug) <p>Action to take when encountering a fatal error.</p> </dd>
</dl> <dl> 
<dt><b>bug</b></dt> 
<dd><i>BUG()</i> on a fatal error, the system will stay in the crashed state and may be still partially usable, but reboot is required for full operation</dd> 
<dt><b>panic</b></dt> 
<dd><i>panic()</i> on a fatal error, depending on other system configuration, this may be followed by a reboot. Please refer to the documentation of kernel boot parameters, e.g. <i>panic</i>, <i>oops</i> or <i>crashkernel</i>.</dd>
</dl>
<dl> 
<dt><b>flushoncommit, noflushoncommit</b></dt> 
<dd>(default: off) <p>This option forces any data dirtied by a write in a prior transaction to commit as part of the current commit, effectively a full filesystem sync.</p> <p>This makes the committed state a fully consistent view of the file system from the application's perspective (i.e. it includes all completed file system operations). This was previously the behavior only when a snapshot was created.</p> <p>When off, the filesystem is consistent but buffered writes may last more than one transaction commit.</p> </dd> 
<dt><b>fragment=&lt;type&gt;</b></dt> 
<dd>(depends on compile-time option CONFIG_BTRFS_DEBUG, since: 4.4, default: off) <p>A debugging helper to intentionally fragment given <i>type</i> of block groups. The type can be <i>data</i>, <i>metadata</i> or <i>all</i>. This mount option should not be used outside of debugging environments and is not recognized if the kernel config option <i>CONFIG_BTRFS_DEBUG</i> is not enabled.</p> </dd> 
<dt><b>nologreplay</b></dt> 
<dd>(default: off, even read-only) <p>The tree-log contains pending updates to the filesystem until the full commit. The log is replayed on next mount, this can be disabled by this option. See also <i>treelog</i>. Note that <i>nologreplay</i> is the same as <i>norecovery</i>.</p> <p><b>Warning:</b></p> </dd>
</dl> <p>Currently, the tree log is replayed even with a read-only mount! To disable that behaviour, mount also with <i>nologreplay</i>.</p><dl> 
<dt><b>max_inline=&lt;bytes&gt;</b></dt> 
<dd>(default: min(2048, page size) ) <p>Specify the maximum amount of space, that can be inlined in a metadata b-tree leaf. The value is specified in bytes, optionally with a K suffix (case insensitive). In practice, this value is limited by the filesystem block size (named <i>sectorsize</i> at mkfs time), and memory page size of the system. In case of sectorsize limit, there's some space unavailable due to b-tree leaf headers. For example, a 4KiB sectorsize, maximum size of inline data is about 3900 bytes.</p> <p>Inlining can be completely turned off by specifying 0. This will increase data block slack if file sizes are much smaller than block size but will reduce metadata consumption in return.</p> <p><b>Note:</b></p> </dd>
</dl> <p>The default value has changed to 2048 in kernel 4.6.</p><dl> 
<dt><b>metadata_ratio=&lt;value&gt;</b></dt> 
<dd>(default: 0, internal logic) <p>Specifies that 1 metadata chunk should be allocated after every <i>value</i> data chunks. Default behaviour depends on internal logic, some percent of unused metadata space is attempted to be maintained but is not always possible if there's not enough space left for chunk allocation. The option could be useful to override the internal logic in favor of the metadata allocation if the expected workload is supposed to be metadata intense (snapshots, reflinks, xattrs, inlined files).</p> </dd> 
<dt><b>norecovery</b></dt> 
<dd>(since: 4.5, default: off) <p>Do not attempt any data recovery at mount time. This will disable <i>logreplay</i> and avoids other write operations. Note that this option is the same as <i>nologreplay</i>.</p> <p><b>Note:</b></p> </dd>
</dl> <p>The opposite option <i>recovery</i> used to have different meaning but was changed for consistency with other filesystems, where <i>norecovery</i> is used for skipping log replay. BTRFS does the same and in general will try to avoid any write operations.</p><dl> 
<dt><b>rescan_uuid_tree</b></dt> 
<dd>(since: 3.12, default: off) <p>Force check and rebuild procedure of the UUID tree. This should not normally be needed. Alternatively the tree can be cleared from userspace by command btrfs rescue clear-uuid-tree &lt;#man-rescue-clear-uuid-tree&gt; and then it will be automatically rebuilt in kernel (the mount option is not needed in that case).</p> </dd> 
<dt><b>rescue</b></dt> 
<dd>(since: 5.9) <p>Modes allowing mount with damaged filesystem structures, all requires the filesystem to be mounted read-only and doesn't allow remount to read-write. This is supposed to provide unified and more fine grained tuning of errors that affect filesystem operation.</p> </dd>
</dl> <ul> <li><i>usebackuproot</i> (since 5.9) <p>Try to use backup root slots inside super block. Replaces standalone option <i>usebackuproot</i></p> </li> <li><i>nologreplay</i> (since 5.9) <p>Do not replay any dirty logs. Replaces standalone option <i>nologreplay</i></p> </li> <li><i>ignorebadroots</i>, <i>ibadroots</i> (since: 5.11) <p>Ignore bad tree roots, greatly improve the chance for data salvage.</p> </li> <li><i>ignoredatacsums</i>, <i>idatacsums</i> (since: 5.11) <p>Ignore data checksum verification.</p> </li> <li><i>ignoremetacsums</i>, <i>imetacsums</i> (since 6.12) <p>Ignore metadata checksum verification, useful for interrupted checksum conversion.</p> </li> <li><i>all</i> (since: 5.9) <p>Enable all supported rescue options.</p> </li>
</ul>
<dl> 
<dt><b>skip_balance</b></dt> 
<dd>(since: 3.3, default: off) <p>Skip automatic resume of an interrupted balance operation. The operation can later be resumed with <b>btrfs balance resume</b>, or the paused state can be removed with <b>btrfs balance cancel</b>. The default behaviour is to resume an interrupted balance immediately after the filesystem is mounted.</p> </dd> 
<dt><b>space_cache, space_cache=&lt;version&gt;, nospace_cache</b></dt> 
<dd>(<i>nospace_cache</i> since: 3.2, <i>space_cache=v1</i> and <i>space_cache=v2</i> since 4.5, default: <i>space_cache=v2</i>) <p>Options to control the free space cache. The free space cache greatly improves performance when reading block group free space into memory. However, managing the space cache consumes some resources, including a small amount of disk space.</p> <p>There are two implementations of the free space cache. The original one, referred to as <i>v1</i>, used to be a safe default but has been superseded by <i>v2</i>. The <i>v1</i> space cache can be disabled at mount time with <i>nospace_cache</i> without clearing.</p> <p>On very large filesystems (many terabytes) and certain workloads, the performance of the <i>v1</i> space cache may degrade drastically. The <i>v2</i> implementation, which adds a new b-tree called the free space tree, addresses this issue. Once enabled, the <i>v2</i> space cache will always be used and cannot be disabled unless it is cleared. Use <i>clear_cache,space_cache=v1</i> or <i>clear_cache,nospace_cache</i> to do so. If <i>v2</i> is enabled, and <i>v1</i> space cache will be cleared (at the first mount) and kernels without <i>v2</i> support will only be able to mount the filesystem in read-only mode. On an unmounted filesystem the caches (both versions) can be cleared by &quot;btrfs check --clear-space-cache&quot;.</p> <p>The <a href="/docs/linux/man/8-btrfs-check/">btrfs-check</a>(8) &lt;&gt; and <i>:doc:`mkfs.btrfs</i> commands have full <i>v2</i> free space cache support since v4.19.</p> <p>If a version is not explicitly specified, the default implementation will be chosen, which is <i>v2</i>.</p> </dd> 
<dt><b>ssd, ssd_spread, nossd, nossd_spread</b></dt> 
<dd>(default: SSD autodetected) <p>Options to control SSD allocation schemes. By default, BTRFS will enable or disable SSD optimizations depending on status of a device with respect to rotational or non-rotational type. This is determined by the contents of <b>/sys/block/DEV/queue/rotational</b>). If it is 0, the <i>ssd</i> option is turned on. The option <i>nossd</i> will disable the autodetection.</p> <p>The optimizations make use of the absence of the seek penalty that's inherent for the rotational devices. The blocks can be typically written faster and are not offloaded to separate threads.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Since 4.14, the block layout optimizations have been dropped. This used to help with first generations of SSD devices. Their FTL (flash translation layer) was not effective and the optimization was supposed to improve the wear by better aligning blocks. This is no longer true with modern SSD devices and the optimization had no real benefit. Furthermore it caused increased fragmentation. The layout tuning has been kept intact for the option <i>ssd_spread</i>.</p><p>The <i>ssd_spread</i> mount option attempts to allocate into bigger and aligned chunks of unused space, and may perform better on low-end SSDs. <i>ssd_spread</i> implies <i>ssd</i>, enabling all other SSD heuristics as well. The option <i>nossd</i> will disable all SSD options while <i>nossd_spread</i> only disables <i>ssd_spread</i>.</p>
<dl> 
<dt><b>subvol=&lt;path&gt;</b></dt> 
<dd>Mount subvolume from <i>path</i> rather than the toplevel subvolume. The <i>path</i> is always treated as relative to the toplevel subvolume. This mount option overrides the default subvolume set for the given filesystem.</dd> 
<dt><b>subvolid=&lt;subvolid&gt;</b></dt> 
<dd>Mount subvolume specified by a <i>subvolid</i> number rather than the toplevel subvolume. You can use <b>btrfs subvolume list</b> of <b>btrfs subvolume show</b> to see subvolume ID numbers. This mount option overrides the default subvolume set for the given filesystem. <p><b>Note:</b></p> </dd>
</dl> <p>If both <i>subvolid</i> and <i>subvol</i> are specified, they must point at the same subvolume, otherwise the mount will fail.</p><dl> 
<dt><b>thread_pool=&lt;number&gt;</b></dt> 
<dd>(default: min(NRCPUS + 2, 8) ) <p>The number of worker threads to start. NRCPUS is number of on-line CPUs detected at the time of mount. Small number leads to less parallelism in processing data and metadata, higher numbers could lead to a performance hit due to increased locking contention, process scheduling, cache-line bouncing or costly data transfers between local CPU memories.</p> </dd> 
<dt><b>treelog, notreelog</b></dt> 
<dd>(default: on) <p>Enable the tree logging used for <i>fsync</i> and <i>O_SYNC</i> writes. The tree log stores changes without the need of a full filesystem sync. The log operations are flushed at sync and transaction commit. If the system crashes between two such syncs, the pending tree log operations are replayed during mount.</p> <p><b>Warning:</b></p> </dd>
</dl> <p>Currently, the tree log is replayed even with a read-only mount! To disable that behaviour, also mount with <i>nologreplay</i>.</p><p>The tree log could contain new files/directories, these would not exist on a mounted filesystem if the log is not replayed.</p>
<dl> 
<dt><b>usebackuproot</b></dt> 
<dd>(since: 4.6, default: off) <p>Enable autorecovery attempts if a bad tree root is found at mount time. Currently this scans a backup list of several previous tree roots and tries to use the first readable. This can be used with read-only mounts as well.</p> <p><b>Note:</b></p> </dd>
</dl> <p>This option has replaced <i>recovery</i> which has been deprecated.</p><dl> 
<dt><b>user_subvol_rm_allowed</b></dt> 
<dd>(default: off) <p>Allow subvolumes to be deleted by their respective owner. Otherwise, only the root user can do that.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Historically, any user could create a snapshot even if he was not owner of the source subvolume, the subvolume deletion has been restricted for that reason. The subvolume creation has been restricted but this mount option is still required. This is a usability issue. Since 4.18, the <a href="/docs/linux/man/2-rmdir/">rmdir</a>(2) &lt;https://man7.org/linux/man-pages/man2/rmdir.2.html&gt; syscall can delete an empty subvolume just like an ordinary directory. Whether this is possible can be detected at runtime, see <i>rmdir_subvol</i> feature in <i>FILESYSTEM FEATURES</i>.</p><h3>DEPRECATED MOUNT OPTIONS</h3>
<p>List of mount options that have been removed, kept for backward compatibility.</p> <dl> 
<dt><b>recovery</b></dt> 
<dd>(since: 3.2, default: off, deprecated since: 4.5) <p><b>Note:</b></p> </dd>
</dl> <p>This option has been replaced by <i>usebackuproot</i> and should not be used but will work on 4.5+ kernels.</p><dl> 
<dt><b>inode_cache, noinode_cache</b></dt> 
<dd>(removed in: 5.11, since: 3.0, default: off) <p><b>Note:</b></p> </dd>
</dl> <p>The functionality has been removed in 5.11, any stale data created by previous use of the <i>inode_cache</i> option can be removed by btrfs rescue clear-ino-cache &lt;#man-rescue-clear-ino-cache&gt;.</p><dl> 
<dt><b>check_int, check_int_data, check_int_print_mask=&lt;value&gt;</b></dt> 
<dd>(removed in: 6.7, since: 3.0, default: off) <p>These debugging options control the behavior of the integrity checking module (the BTRFS_FS_CHECK_INTEGRITY config option required). The main goal is to verify that all blocks from a given transaction period are properly linked.</p> <p><i>check_int</i> enables the integrity checker module, which examines all block write requests to ensure on-disk consistency, at a large memory and CPU cost.</p> <p><i>check_int_data</i> includes extent data in the integrity checks, and implies the <i>check_int</i> option.</p> <p><i>check_int_print_mask</i> takes a bit mask of BTRFSIC_PRINT_MASK_* values as defined in <i>fs/btrfs/check-integrity.c</i>, to control the integrity checker module behavior.</p> <p>See comments at the top of <i>fs/btrfs/check-integrity.c</i> for more information.</p> </dd>
</dl><h3>NOTES ON GENERIC MOUNT OPTIONS</h3>
<p>Some of the general mount options from <a href="/docs/linux/man/8-mount/">mount</a>(8) &lt;https://man7.org/linux/man-pages/man8/mount.8.html&gt; that affect BTRFS and are worth mentioning.</p> <dl> 
<dt><b>context</b></dt> 
<dd>The context refers to the SELinux contexts and policy definitions passed as mount options. This works properly since version v6.8 (because the mount option parser of BTRFS was ported to new API that also understood the options).</dd> 
<dt><b>noatime</b></dt> 
<dd>under read intensive work-loads, specifying <i>noatime</i> significantly improves performance because no new access time information needs to be written. Without this option, the default is <i>relatime</i>, which only reduces the number of inode atime updates in comparison to the traditional <i>strictatime</i>. The worst case for atime updates under <i>relatime</i> occurs when many files are read whose atime is older than 24 h and which are freshly snapshotted. In that case the atime is updated and COW happens - for each file - in bulk. See also &lt;https://lwn.net/Articles/499293/&gt; - <i>Atime and btrfs: a bad combination? (LWN, 2012-05-31)</i>. <p>Note that <i>noatime</i> may break applications that rely on atime uptimes like the venerable Mutt (unless you use <i>maildir</i> mailboxes).</p> </dd>
</dl><h2>FILESYSTEM FEATURES</h2>
<p>The basic set of filesystem features gets extended over time. The backward compatibility is maintained and the features are optional, need to be explicitly asked for so accidental use will not create incompatibilities.</p>
<p>There are several classes and the respective tools to manage the features:</p> <dl> 
<dt><b>at mkfs time only</b></dt> 
<dd>This is namely for core structures, like the b-tree nodesize or checksum algorithm, see <a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt; for more details.</dd> 
<dt><b>after mkfs, on an unmounted filesystem</b></dt> 
<dd>Features that may optimize internal structures or add new structures to support new functionality, see <a href="/docs/linux/man/8-btrfstune/">btrfstune</a>(8) &lt;&gt;. The command <b>btrfs inspect-internal dump-super /dev/sdx</b> will dump a superblock, you can map the value of <i>incompat_flags</i> to the features listed below</dd> 
<dt><b>after mkfs, on a mounted filesystem</b></dt> 
<dd>The features of a filesystem (with a given UUID) are listed in <b>/sys/fs/btrfs/UUID/features/</b>, one file per feature. The status is stored inside the file. The value <i>1</i> is for enabled and active, while <i>0</i> means the feature was enabled at mount time but turned off afterwards. <p>Whether a particular feature can be turned on a mounted filesystem can be found in the directory <b>/sys/fs/btrfs/features/</b>, one file per feature. The value <i>1</i> means the feature can be enabled.</p> </dd>
</dl><p>List of features (see also <a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt; section FILESYSTEM FEATURES &lt;#man-mkfs-filesystem-features&gt;):</p> <dl> 
<dt><b>big_metadata</b></dt> 
<dd>(since: 3.4, not shown since: 6.0) <p>the filesystem uses <i>nodesize</i> for metadata blocks, this can be bigger than the page size,</p> </dd> 
<dt><b>block_group_tree</b></dt> 
<dd>(since: 6.1) <p>block group item representation using a dedicated b-tree, this can greatly reduce mount time for large filesystems</p> </dd> 
<dt><b>compress_lzo</b></dt> 
<dd>(since: 2.6.38) <p>the <i>lzo</i> compression has been used on the filesystem, either as a mount option or via <b>btrfs filesystem defrag</b>.</p> </dd> 
<dt><b>compress_zstd</b></dt> 
<dd>(since: 4.14) <p>the <i>zstd</i> compression has been used on the filesystem, either as a mount option or via <b>btrfs filesystem defrag</b>.</p> </dd> 
<dt><b>default_subvol</b></dt> 
<dd>(since: 2.6.34) <p>the default subvolume has been set on the filesystem</p> </dd> 
<dt><b>extended_iref</b></dt> 
<dd>(since: 3.7) <p>increased hardlink limit per file in a directory to 65536, older kernels supported a varying number of hardlinks depending on the sum of all file name sizes that can be stored into one metadata block</p> </dd> 
<dt><b>free_space_tree</b></dt> 
<dd>(since: 4.5) <p>free space representation using a dedicated b-tree, successor of v1 space cache</p> </dd> 
<dt><b>metadata_uuid</b></dt> 
<dd>(since: 5.0) <p>the main filesystem UUID is the metadata_uuid, which stores the new UUID only in the superblock while all metadata blocks still have the UUID set at mkfs time, see <a href="/docs/linux/man/8-btrfstune/">btrfstune</a>(8) &lt;&gt; for more</p> </dd> 
<dt><b>mixed_backref</b></dt> 
<dd>(since: 2.6.31) <p>the last major disk format change, improved backreferences, now default</p> </dd> 
<dt><b>mixed_groups</b></dt> 
<dd>(since: 2.6.37) <p>mixed data and metadata block groups, i.e. the data and metadata are not separated and occupy the same block groups, this mode is suitable for small volumes as there are no constraints how the remaining space should be used (compared to the split mode, where empty metadata space cannot be used for data and vice versa)</p> <p>on the other hand, the final layout is quite unpredictable and possibly highly fragmented, which means worse performance</p> </dd> 
<dt><b>no_holes</b></dt> 
<dd>(since: 3.14) <p>improved representation of file extents where holes are not explicitly stored as an extent, saves a few percent of metadata if sparse files are used</p> </dd> 
<dt><b>raid1c34</b></dt> 
<dd>(since: 5.5) <p>extended RAID1 mode with copies on 3 or 4 devices respectively</p> </dd> 
<dt><b>raid_stripe_tree</b></dt> 
<dd>(since: 6.7, CONFIG_BTRFS_EXPERIMENTAL) <p>a separate tree for tracking file extents on RAID profiles</p> </dd> 
<dt><b>RAID56</b></dt> 
<dd>(since: 3.9) <p>the filesystem contains or contained a RAID56 profile of block groups</p> </dd> 
<dt><b>remap_tree</b></dt> 
<dd>(since: 7.0, experimental) <p>tree with virtual-to-virtual block address mapping</p> </dd> 
<dt><b>rmdir_subvol</b></dt> 
<dd>(since: 4.18) <p>indicate that <a href="/docs/linux/man/2-rmdir/">rmdir</a>(2) &lt;https://man7.org/linux/man-pages/man2/rmdir.2.html&gt; syscall can delete an empty subvolume just like an ordinary directory. Note that this feature only depends on the kernel version.</p> </dd> 
<dt><b>skinny_metadata</b></dt> 
<dd>(since: 3.10) <p>reduced-size metadata for extent references, saves a few percent of metadata</p> </dd> 
<dt><b>send_stream_version</b></dt> 
<dd>(since: 5.10) <p>number of the highest supported send stream version, experimental features depend on CONFIG_BTRFS_EXPERIMENTAL</p> </dd> 
<dt><b>simple_quota</b></dt> 
<dd>(since: 6.7) <p>simplified quota accounting</p> </dd> 
<dt><b>supported_checksums</b></dt> 
<dd>(since: 5.5) <p>list of checksum algorithms supported by the kernel module, the respective modules or built-in implementing the algorithms need to be present to mount the filesystem, see section CHECKSUM ALGORITHMS.</p> </dd> 
<dt><b>supported_sectorsizes</b></dt> 
<dd>(since: 5.13) <p>list of values that are accepted as sector sizes (<b>mkfs.btrfs --sectorsize</b>) by the running kernel</p> </dd> 
<dt><b>supported_rescue_options</b></dt> 
<dd>(since: 5.11) <p>list of values for the mount option <i>rescue</i> that are supported by the running kernel, see <a href="/docs/linux/man/5-btrfs/">btrfs</a>(5) &lt;&gt;</p> </dd> 
<dt><b>vefity</b></dt> 
<dd>(since: 5.15, CONFIG_FS_VERITY) <p>the fs-verity read-only file-based authenticity protection can be enabled filesystems</p> </dd> 
<dt><b>zoned</b></dt> 
<dd>(since: 5.12, CONFIG_BLK_DEV_ZONED) <p>zoned mode is allocation/write friendly to host-managed zoned devices, allocation space is partitioned into fixed-size zones that must be updated sequentially, see section ZONED MODE</p> </dd>
</dl><h2>SWAPFILE SUPPORT</h2>
<p>A swapfile, when active, is a file-backed swap area. It is supported since kernel 5.0. Use <a href="/docs/linux/man/8-swapon/">swapon</a>(8) &lt;https://man7.org/linux/man-pages/man8/swapon.8.html&gt; to activate it, until then (respectively again after deactivating it with <a href="/docs/linux/man/8-swapoff/">swapoff</a>(8) &lt;https://man7.org/linux/man-pages/man8/swapoff.8.html&gt;) it's just a normal file (with NODATACOW set), for which the special restrictions for active swapfiles don't apply.</p>
<p>There are some limitations of the implementation in BTRFS and Linux swap subsystem:</p> <ul> <li>filesystem - must be only single device</li> <li>filesystem - must have only <i>single</i> data profile</li> <li>subvolume - cannot be snapshotted if it contains any active swapfiles</li> <li>swapfile - must be preallocated (i.e. no holes)</li> <li>swapfile - must be NODATACOW (i.e. also NODATASUM, no compression)</li>
</ul><p>The limitations come namely from the COW-based design and mapping layer of blocks that allows the advanced features like relocation and multi-device filesystems. However, the swap subsystem expects simpler mapping and no background changes of the file block location once they've been assigned to swap. The constraints mentioned above (single device and single profile) are related to the swapfile itself, i.e. the extents and their placement. It is possible to create swapfile on multi-device filesystem as long as the extents are on one device but this cannot be affected by user and depends on free space fragmentation and available unused space for new chunks.</p>
<p>With active swapfiles, the following whole-filesystem operations will skip some block groups or may fail:</p> <ul> <li>balance - block groups with extents of any active swapfiles are skipped and reported through dmesg, the rest will be processed normally</li> <li>scrub - ditto</li> <li>resize grow - unaffected</li> <li>resize shrink - works as long as the extents of any active swapfiles are outside of the shrunk range</li> <li>device add - if the new devices do not interfere with any already active swapfiles this operation will work, though no new swapfile can be activated afterwards</li> <li>device delete - if the device has been added as above, it can be also deleted</li> <li>device replace - ditto</li>
</ul><p>The above limitations will significantly affect btrfs maintenance routines, namely balance and scrub. Balance and scrub will skip those block groups which have extents of an active swapfile on them, and those block groups may also contain extents belonging to other files. This means swapfiles will have an amplified impact, much larger than the size of the swapfile itself.</p>
<p>For balance, it means data block groups may not be properly balanced, causing unbalanced data/metadata usage, which can lead to early ENOSPC errors.</p>
<p>For scrub, it means data block groups may not be verified, degrading the integrity of data.</p>
<p>Users should be aware of the impact when using swapfiles alongside other data. This is especially discouraged for root filesystem.</p>
<p>When there are no active swapfiles and a whole-filesystem exclusive operation is running (e.g. balance, device delete, shrink), the swapfiles cannot be temporarily activated. The operation must finish first.</p>
<p>To create and activate a swapfile run the following commands:</p> 
<pre># truncate -s 0 swapfile
# chattr +C swapfile
# fallocate -l 2G swapfile
# chmod 0600 swapfile
# mkswap swapfile
# swapon swapfile
</pre>
<p>Since version 6.1 it's possible to create the swapfile in a single command (except the activation):</p> 
<pre># btrfs filesystem mkswapfile --size 2G swapfile
# swapon swapfile
</pre>
<p>Please note that the UUID returned by the <i>mkswap</i> utility identifies the swap &quot;filesystem&quot; and because it's stored in a file, it's not generally visible and usable as an identifier unlike if it was on a block device.</p>
<p>Once activated the file will appear in <b>/proc/swaps</b>:</p> 
<pre># cat /proc/swaps
Filename          Type          Size           Used      Priority
/path/swapfile    file          2097152        0         -2
</pre>
<p>The swapfile can be created as one-time operation or, once properly created, activated on each boot by the <b>swapon -a</b> command (usually started by the service manager). Add the following entry to <i>/etc/fstab</i>, assuming the filesystem that provides the <i>/path</i> has been already mounted at this point. Additional mount options relevant for the swapfile can be set too (like priority, not the BTRFS mount options).</p> 
<pre>/path/swapfile        none        swap        defaults      0 0
</pre>
<p>From now on the subvolume with the active swapfile cannot be snapshotted until the swapfile is deactivated again by <b>swapoff</b>. Then the swapfile is a regular file and the subvolume can be snapshotted again, though this would prevent another activation any swapfile that has been snapshotted. New swapfiles (not snapshotted) can be created and activated.</p>
<p>Otherwise, an inactive swapfile does not affect the containing subvolume. Activation creates a temporary in-memory status and prevents some file operations, but is not stored permanently.</p> <h2>HIBERNATION</h2>
<p>A swapfile can be used for hibernation but it's not straightforward. Before hibernation a resume offset must be written to file <i>/sys/power/resume_offset</i> or the kernel command line parameter <i>resume_offset</i> must be set.</p>
<p>The value is the physical offset on the device. Note that <b>this is not the same</b> <b>value that</b> <b>filefrag</b> <b>prints as physical offset!</b></p>
<p>Btrfs filesystem uses mapping between logical and physical addresses but here the physical can still map to one or more device-specific physical block addresses. It's the device-specific physical offset that is suitable as resume offset.</p>
<p>Since version 6.1 there's a command btrfs inspect-internal map-swapfile &lt;#man-inspect-map-swapfile&gt; that will print the device physical offset and the adjusted value for <b>/sys/power/resume_offset</b>. Note that the value is divided by page size, i.e. it's not the offset itself.</p> 
<pre># btrfs filesystem mkswapfile swapfile
# btrfs inspect-internal map-swapfile swapfile
Physical start: 811511726080
Resume offset:     198122980
</pre>
<p>For scripting and convenience the option <i>-r</i> will print just the offset:</p> 
<pre># btrfs inspect-internal map-swapfile -r swapfile
198122980
</pre>
<p>The command <b>map-swapfile</b> also verifies all the requirements, i.e. no holes, single device, etc.</p> <h2>TROUBLESHOOTING</h2>
<p>If the swapfile activation fails please verify that you followed all the steps above or check the system log (e.g. <b>dmesg</b> or <b>journalctl</b>) for more information.</p>
<p>Notably, the <b>swapon</b> utility exits with a message that does not say what failed:</p> 
<pre># swapon /path/swapfile
swapon: /path/swapfile: swapon failed: Invalid argument
</pre>
<p>The specific reason is likely to be printed to the system log by the btrfs module:</p> 
<pre># journalctl -t kernel | grep swapfile
kernel: BTRFS warning (device sda): swapfile must have single data profile
</pre>
<h2>CHECKSUM ALGORITHMS</h2>
<p>Data and metadata are checksummed by default. The checksum is calculated before writing and verified after reading the blocks from devices. The whole metadata block has an inline checksum stored in the b-tree node header. Each data block has a detached checksum stored in the checksum tree.</p>
<p><b>Note:</b></p> <p>Since a data checksum is calculated just before submitting to the block device, btrfs has a strong requirement that the corresponding data block must not be modified until the writeback is finished.</p><p>This requirement is met for a buffered write as btrfs has the full control on its page cache, but a direct write (<b>O_DIRECT</b>) bypasses page cache, and btrfs can not control the direct IO buffer (as it can be in user space memory). Thus it's possible that a user space program modifies its direct write buffer before the buffer is fully written back, and this can lead to a data checksum mismatch.</p>
<p>To avoid this, kernel starting with version 6.14 will force a direct write to fall back to buffered, if the inode requires a data checksum. This will bring a small performance penalty. If you require true zero-copy direct writes, then set the <b>NODATASUM</b> flag for the inode and make sure the direct IO buffer is fully aligned to block size.</p>
<p>There are several checksum algorithms supported. The default and backward compatible algorithm is <i>crc32c</i>. Since kernel 5.5 there are three more with different characteristics and trade-offs regarding speed and strength. The following list may help you to decide which one to select.</p> <dl> 
<dt><b>CRC32C (32 bits digest)</b></dt> 
<dd>Default, best backward compatibility. Very fast, modern CPUs have instruction-level support, not collision-resistant but still good error detection capabilities.</dd> 
<dt><b>XXHASH (64 bits digest)</b></dt> 
<dd>Can be used as CRC32C successor. Very fast, optimized for modern CPUs utilizing instruction pipelining, good collision resistance and error detection.</dd> 
<dt><b>SHA256 (256 bits digest)</b></dt> 
<dd>Cryptographic-strength hash. Relatively slow but with possible CPU instruction acceleration or specialized hardware cards. FIPS certified and in wide use.</dd> 
<dt><b>BLAKE2b (256 bits digest)</b></dt> 
<dd>Cryptographic-strength hash. Relatively fast, with possible CPU acceleration using SIMD extensions. Not standardized but based on BLAKE which was a SHA3 finalist, in wide use. The algorithm used is BLAKE2b-256 that's optimized for 64-bit platforms.</dd>
</dl><p>The <i>digest size</i> affects overall size of data block checksums stored in the filesystem. The metadata blocks have a fixed area up to 256 bits (32 bytes), so there's no increase. Each data block has a separate checksum stored, with additional overhead of the b-tree leaves.</p>
<p>Approximate relative performance of the algorithms, measured against CRC32C using implementations on a 11th gen 3.6GHz intel CPU:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Digest</td> <td style="border-right-style: solid;">Cycles/4KiB</td> <td style="border-right-style: solid;">Ratio</td> <td>Implementation</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">CRC32C</td> <td style="border-right-style: solid;">470</td> <td style="border-right-style: solid;">1.00</td> <td>CPU instruction, PCL combination</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">XXHASH</td> <td style="border-right-style: solid;">870</td> <td style="border-right-style: solid;">1.9</td> <td>reference impl.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">SHA256</td> <td style="border-right-style: solid;">7600</td> <td style="border-right-style: solid;">16</td> <td>libgcrypt</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">SHA256</td> <td style="border-right-style: solid;">8500</td> <td style="border-right-style: solid;">18</td> <td>openssl</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">SHA256</td> <td style="border-right-style: solid;">8700</td> <td style="border-right-style: solid;">18</td> <td>botan</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">SHA256</td> <td style="border-right-style: solid;">32000</td> <td style="border-right-style: solid;">68</td> <td>builtin, CPU instruction</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">SHA256</td> <td style="border-right-style: solid;">37000</td> <td style="border-right-style: solid;">78</td> <td>libsodium</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">SHA256</td> <td style="border-right-style: solid;">78000</td> <td style="border-right-style: solid;">166</td> <td>builtin, reference impl.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BLAKE2b</td> <td style="border-right-style: solid;">10000</td> <td style="border-right-style: solid;">21</td> <td>builtin/AVX2</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BLAKE2b</td> <td style="border-right-style: solid;">10900</td> <td style="border-right-style: solid;">23</td> <td>libgcrypt</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BLAKE2b</td> <td style="border-right-style: solid;">13500</td> <td style="border-right-style: solid;">29</td> <td>builtin/SSE41</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BLAKE2b</td> <td style="border-right-style: solid;">13700</td> <td style="border-right-style: solid;">29</td> <td>libsodium</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BLAKE2b</td> <td style="border-right-style: solid;">14100</td> <td style="border-right-style: solid;">30</td> <td>openssl</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">BLAKE2b</td> <td style="border-right-style: solid;">14500</td> <td style="border-right-style: solid;">31</td> <td>kcapi</td> </tr> <tr> <td style="border-right-style: solid;">BLAKE2b</td> <td style="border-right-style: solid;">14500</td> <td style="border-right-style: solid;">34</td> <td>builtin, reference impl.</td> </tr>
</table>
<p><b>Note:</b></p> <p>Since kernel v6.16 the accelerated implementation is always used if available.</p><p>Many kernels are configured with SHA256 as built-in and not as a module. Up to kernel v6.15 the accelerated versions are however provided by the modules and must be loaded explicitly (<b>modprobe sha256</b>) before mounting the filesystem to make use of them. You can check in <b>/sys/fs/btrfs/FSID/checksum</b> which one is used. If you see <i>sha256-generic</i>, then you may want to unmount and mount the filesystem again. Changing that on a mounted filesystem is not possible.</p>
<p>Check the file <b>/proc/crypto</b>, when the implementation is built-in, you'd find:</p> 
<pre>name         : sha256
driver       : sha256-generic
module       : kernel
priority     : 100
...
</pre>
<p>While accelerated implementation is e.g.:</p> 
<pre>name         : sha256
driver       : sha256-avx2
module       : sha256_ssse3
priority     : 170
...
</pre>
<h2>COMPRESSION</h2>
<p>Btrfs supports transparent file compression. There are three algorithms available: ZLIB, LZO and ZSTD (since v4.14), with various levels. The compression happens on the level of file extents and the algorithm is selected by file property, mount option or by a defrag command. You can have a single btrfs mount point that has some files that are uncompressed, some that are compressed with LZO, some with ZLIB, for instance (though you may not want it that way, it is supported).</p>
<p>Once the compression is set, all newly written data will be compressed, i.e. existing data are untouched. Data are split into smaller chunks (128KiB) before compression to make random rewrites possible without a high performance hit. Due to the increased number of extents the metadata consumption is higher. The chunks are compressed in parallel.</p>
<p>The algorithms can be characterized as follows regarding the speed/ratio trade-offs:</p> <dl> 
<dt><b>ZLIB</b></dt> 

</dl> <ul> <li>slower, higher compression ratio</li> <li>levels: 1 to 9, mapped directly, default level is 3</li> <li>good backward compatibility</li>
</ul>
<dl> 
<dt><b>LZO</b></dt> 

</dl> <ul> <li>faster compression and decompression than ZLIB, worse compression ratio, designed to be fast</li> <li>no levels</li> <li>good backward compatibility</li>
</ul>
<dl> 
<dt><b>ZSTD</b></dt> 

</dl> <ul> <li>compression comparable to ZLIB with higher compression/decompression speeds and different ratio</li> <li>levels: -15..15, mapped directly, default is 3</li> <li>support since 4.14</li> <li>levels 1..15 supported since 5.1</li> <li>levels -15..-1 supported since 6.15</li>
</ul>
<p>The differences depend on the actual data set and cannot be expressed by a single number or recommendation. Higher levels consume more CPU time and may not bring a significant improvement, lower levels are close to real time.</p> <h2>HOW TO ENABLE COMPRESSION</h2>
<p>Typically the compression can be enabled on the whole filesystem, specified for the mount point. Note that the compression mount options are shared among all mounts of the same filesystem, either bind mounts or subvolume mounts. Please refer to <a href="/docs/linux/man/5-btrfs/">btrfs</a>(5) &lt;&gt; section MOUNT OPTIONS.</p> 
<pre>$ mount -o compress=zstd /dev/sdx /mnt
</pre>
<p>This will enable the <b>zstd</b> algorithm on the default level (which is 3). The level can be specified manually too like <b>zstd:3</b>. Higher levels compress better at the cost of time. This in turn may cause increased write latency, low levels are suitable for real-time compression and on reasonably fast CPU don't cause noticeable performance drops.</p> 
<pre>$ btrfs filesystem defrag -czstd file
</pre>
<p>The command above will start defragmentation of the whole <i>file</i> and apply the compression, regardless of the mount option. The compression level can be also specified with the <b>--level</b> or <b>-L</b> argument as of version <b>6.14</b>. The compression algorithm is not persistent and applies only to the defragmentation command, for any other writes other compression settings apply.</p>
<p>Persistent settings on a per-file basis can be set in two ways:</p> 
<pre>$ chattr +c file
$ btrfs property set file compression zstd
</pre>
<p>The first command is using legacy interface of file attributes inherited from ext2 filesystem and is not flexible, so by default the <i>zlib</i> compression is set. The other command sets a property on the file with the given algorithm. (Note: setting level that way is not yet implemented.)</p> <h2>COMPRESSION LEVELS</h2>
<p>The level support of ZLIB has been added in v4.14, LZO does not support levels (the kernel implementation provides only one), ZSTD level support has been added in v5.1 and the negative levels in v6.15.</p>
<p>There are 9 levels of ZLIB supported (1 to 9), mapping 1:1 from the mount option to the algorithm defined level. The default is level 3, which provides the reasonably good compression ratio and is still reasonably fast. The difference in compression gain of levels 7, 8 and 9 is comparable but the higher levels take longer.</p>
<p>The ZSTD support includes levels -15..15, a subset of full range of what ZSTD provides. Levels -15..-1 are real-time with worse compression ratio, levels 1..3 are near real-time with good compression, 4..8 are slower with improved compression and 9..15 try even harder though the resulting size may not be significantly improved. Higher levels also require more memory and as they need more CPU the system performance is affected.</p>
<p>Level 0 always maps to the default. The compression level does not affect compatibility.</p> <h2>EXCEPTIONS</h2>
<p>Any file that has been touched by the <i>fallocate</i> system call will always be excepted from compression even if <i>force-compress</i> mount option is used.</p>
<p>The reason for this is that a successful <i>fallocate</i> call must guarantee that future writes to the allocated range will not fail because of lack of space. This is difficult to guarantee in a COW filesystem. To reduce the chances of it happening, btrfs preallocates space and disables compression for the file.</p>
<p>As a workaround, one can trigger a compressed rewrite for such a file using the <i>btrfs defrag</i> command. Be aware that if the file is touched again by the <i>fallocate</i> system call, it will be excepted again from compression for all the new data written to it.</p> <h2>INCOMPRESSIBLE DATA</h2>
<p>Files with already compressed data or with data that won't compress well with the CPU and memory constraints of the kernel implementations are using a simple decision logic. If the first portion of data being compressed is not smaller than the original, the compression of the whole file is disabled. Unless the filesystem is mounted with <i>compress-force</i> in which case btrfs will try compressing every block, falling back to storing the uncompressed version for each block that ends up larger after compression. This is not optimal and subject to optimizations and further development.</p>
<p>If a file is identified as incompressible, a flag is set (<i>NOCOMPRESS</i>) and it's sticky. On that file compression won't be performed unless forced. The flag can be also set by <b>chattr +m</b> (since e2fsprogs 1.46.2) or by properties with value <i>no</i> or <i>none</i>. Empty value will reset it to the default that's currently applicable on the mounted filesystem.</p>
<p>There are two ways to detect incompressible data:</p> <ul> <li>actual compression attempt - data are compressed, if the result is not smaller, it's discarded, so this depends on the algorithm and level</li> <li>pre-compression heuristics - a quick statistical evaluation on the data is performed and based on the result either compression is performed or skipped, the NOCOMPRESS bit is not set just by the heuristic, only if the compression algorithm does not make an improvement</li>
</ul>
<pre>$ lsattr file
---------------------m file
</pre>
<p>Using the forcing compression is not recommended, the heuristics are supposed to decide that and compression algorithms internally detect incompressible data too.</p> <h2>PRE-COMPRESSION HEURISTICS</h2>
<p>The heuristics aim to do a few quick statistical tests on the compressed data in order to avoid probably costly compression that would turn out to be inefficient. Compression algorithms could have internal detection of incompressible data too but this leads to more overhead as the compression is done in another thread and has to write the data anyway. The heuristic is read-only and can utilize cached memory.</p>
<p>The tests performed based on the following: data sampling, long repeated pattern detection, byte frequency, Shannon entropy.</p> <h2>COMPATIBILITY</h2>
<p>Compression requires both data checksums and COW, so either <i>nodatasum</i> or <i>nodatasum</i> mount option/inode flag will result in no compression.</p>
<p>Direct IO reads of compressed data will always fallback to buffered reads.</p>
<p>Direct IO write behavior depends on the inode flag. For inodes with data checksum, direct IO writes always fallback to buffered writes, thus can generate compressed data if the mount option/inode flags allows that.</p>
<p>For inodes without data checksums, direct IO writes will not populate page cache, and since the inode has no data checksums, no compressed data will be generated anyway.</p>
<p>The compression algorithms have been added over time so the version compatibility should be also considered, together with other tools that may access the compressed data like bootloaders.</p> <h2>SYSFS INTERFACE</h2>
<p>Btrfs has a sysfs interface to provide extra knobs.</p>
<p>The top level path is <b>/sys/fs/btrfs/</b>, and the main directory layout is the following:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Relative Path</td> <td style="border-right-style: solid;">Description</td> <td>Version</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">features/</td> <td style="border-right-style: solid;">All supported features</td> <td>3.14</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">UUID/</td> <td style="border-right-style: solid;">Mounted fs UUID</td> <td>3.14</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">UUID/allocation/</td> <td style="border-right-style: solid;">Space allocation info</td> <td>3.14</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">UUID/bdi/</td> <td style="border-right-style: solid;">Backing device info (writeback)</td> <td>5.9</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">UUID/debug/</td> <td style="border-right-style: solid;">Debugging information (optional)</td> <td>5.6</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">UUID/devices/NODE/</td> <td style="border-right-style: solid;">Symlink to each block device sysfs</td> <td>5.6</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">UUID/devinfo/DEVID/</td> <td style="border-right-style: solid;">Btrfs specific info for each device</td> <td>5.6</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">UUID/discard/</td> <td style="border-right-style: solid;">Discard stats and tunables</td> <td>6.1</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">UUID/features/</td> <td style="border-right-style: solid;">Features of the filesystem</td> <td>3.14</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">UUID/qgroups/</td> <td style="border-right-style: solid;">Global qgroup info</td> <td>5.9</td> </tr> <tr> <td style="border-right-style: solid;">UUID/qgroups/LEVEL_ID/</td> <td style="border-right-style: solid;">Info for each qgroup</td> <td>5.9</td> </tr>
</table>
<p>For <b>/sys/fs/btrfs/features/</b> directory, each file means a supported feature of the current kernel. Most files have value 0. Otherwise it depends on the file, value <i>1</i> typically means the feature can be turned on a mounted filesystem. Some directories may depend on a feature (<i>qgroups</i>) or a build config option (<i>debug</i> and <i>CONFIG_BTRFS_DEBUG</i>).</p>
<p>For <b>/sys/fs/btrfs/UUID/features/</b> directory, each file means an enabled feature on the mounted filesystem.</p>
<p>The features share the same name in section FILESYSTEM FEATURES.</p> <h3>UUID</h3>
<p>Files in <b>/sys/fs/btrfs/UUID/</b> directory are:</p> <dl> 
<dt><b>bg_reclaim_threshold</b></dt> 
<dd>(RW, since: 5.19) <p>Used space percentage of total device space to start auto block group claim. Mostly for zoned devices.</p> </dd> 
<dt><b>checksum</b></dt> 
<dd>(RO, since: 5.5) <p>The checksum used for the mounted filesystem. This includes both the checksum type (see section CHECKSUM ALGORITHMS) and the selected implementation (depends on kernel, it used to be type of hardware acceleration):</p> </dd>
</dl> 
<pre>crc32c (crc32c-lib)
</pre>
<dl> 
<dt><b>clone_alignment</b></dt> 
<dd>(RO, since: 3.16) <p>The bytes alignment for <i>clone</i> and <i>dedupe</i> ioctls.</p> </dd> 
<dt><b>commit_stats</b></dt> 
<dd>(RW, since: 6.0) <p>The performance statistics for btrfs transaction commit since the first mount. For debugging or monitoring purposes.</p> <p>Writing into this file will reset the maximum commit duration (<i>max_commit_ms</i>) to 0. The file looks like:</p> </dd>
</dl> 
<pre>commits 70649
last_commit_ms 2
max_commit_ms 131
total_commit_ms 170840
</pre>

<ul> <li><i>commits</i> - number of transaction commits since the first mount</li> <li><i>last_commit_ms</i> - duration in milliseconds of the last commit</li> <li><i>max_commit_ms</i> - maximum time a transaction commit took since first mount or last reset</li> <li><i>total_commit_ms</i> - sum of all transaction commit times</li>
</ul>
<dl> 
<dt><b>exclusive_operation</b></dt> 
<dd>(RO, since: 5.10) <p>Show the running exclusive operation. Check section FILESYSTEM EXCLUSIVE OPERATIONS for details.</p> </dd> 
<dt><b>generation</b></dt> 
<dd>(RO, since: 5.11) <p>Show the generation of the mounted filesystem.</p> </dd> 
<dt><b>label</b></dt> 
<dd>(RW, since: 3.14) <p>Show the current label of the mounted filesystem, followed by a newline (which is otherwise trimmed from the label).</p> </dd> 
<dt><b>metadata_uuid</b></dt> 
<dd>(RO, since: 5.0) <p>Show the metadata UUID of the mounted filesystem. Check <i>metadata_uuid</i> feature for more details.</p> </dd> 
<dt><b>nodesize</b></dt> 
<dd>(RO, since: 3.14) <p>Show the nodesize of the mounted filesystem.</p> </dd> 
<dt><b>quota_override</b></dt> 
<dd>(RW, since: 4.13) <p>Show the current quota override status:</p> </dd>
</dl> <ul> <li>0 no quota override.</li> <li>1 quota override, writes will ignore the existing limit settings</li>
</ul>
<dl> 
<dt><b>read_policy</b></dt> 
<dd>(RW, since: 5.11) <p>Show the current policy for balancing reads from devices. Currently only <b>pid</b> (balance using the process id (pid) value) is supported. More balancing policies are available in experimental build, namely <i>round-robin</i>.</p> </dd> 
<dt><b>sectorsize</b></dt> 
<dd>(RO, since: 3.14) <p>Show the sectorsize of the mounted filesystem.</p> </dd> 
<dt><b>temp_fsid</b></dt> 
<dd>(RO, since 6.7) <p>Indicate that this filesystem got assigned a temporary FSID at mount time, making possible to mount devices with the same FSID.</p> </dd>
</dl><h3>UUID/allocations</h3>
<p>Files and directories in <b>/sys/fs/btrfs/UUID/allocations</b> directory are:</p> <dl> 
<dt><b>global_rsv_reserved</b></dt> 
<dd>(RO, since: 3.14) <p>The used bytes of the global reservation.</p> </dd> 
<dt><b>global_rsv_size</b></dt> 
<dd>(RO, since: 3.14) <p>The total size of the global reservation.</p> </dd> 
<dt><b><i>data/</i>, <i>metadata/</i> and <i>system/</i> directories</b></dt> 
<dd>(RO, since: 5.14) <p>Space info accounting for the 3 block group types.</p> </dd>
</dl><h3>UUID/allocations/{data,metadata,system}</h3>
<p>Files in <b>/sys/fs/btrfs/UUID/allocations/</b><i>data,metadata,system</i> directory are:</p> <dl> 
<dt><b>bg_reclaim_threshold</b></dt> 
<dd>(RW, since: 5.19) <p>Reclaimable space percentage of block group's size (excluding permanently unusable space) to reclaim the block group. Can be used on regular or zoned devices.</p> </dd> 
<dt><b>bytes_*</b></dt> 
<dd>(RO) <p>Values of the corresponding data structures for the given block group type and profile that are used internally and may change rapidly depending on the load.</p> <p>Complete list: bytes_may_use, bytes_pinned, bytes_readonly, bytes_reserved, bytes_used, bytes_zone_unusable</p> </dd> 
<dt><b>chunk_size</b></dt> 
<dd>(RW, since: 6.0) <p>Show the chunk size. Can be changed for data and metadata (independently) and cannot be set for system block group type. Cannot be set for zoned devices as it depends on the fixed device zone size. Upper bound is 10% of the filesystem size, the value must be multiple of 256MiB and greater than 0.</p> </dd> 
<dt><b>disk_total</b></dt> 
<dd>(RO, since: 3.14) <p>Total number of bytes on devices occupied by this block group type.</p> </dd> 
<dt><b>disk_used</b></dt> 
<dd>(RO, since: 3.14) <p>Portion of <i>disk_total</i> in bytes which is used by this block group type.</p> </dd> 
<dt><b>dynamic_reclaim</b></dt> 
<dd>(RW, since: 6.11) <p>Enable or disable dynamic block group reclaim. Use a calculated threshold instead of fixed value in <i>bg_reclaim_threshold</i>.</p> </dd> 
<dt><b>flags</b></dt> 
<dd>(RO, since: 6.11) <p>Raw decimal value of block group flags.</p> </dd> 
<dt><b>force_chunk_alloc</b></dt> 
<dd>(RW, since: 6.0, CONFIG_BTRFS_DEBUG) <p>(Privileged write.) Force allocation of a new chunk of this block group type. Note his can cause <i>ENOSPC</i>, users should know what they're doing.</p> </dd> 
<dt><b>periodic_reclaim</b></dt> 
<dd>(RW, since: 6.11) <p>Enable or disable periodic block group reclaim based on <i>bg_reclaim_threshold</i>.</p> </dd> 
<dt><b>reclaim_bytes</b></dt> 
<dd>(RO, since: 6.11) <p>Monotonically increasing counter of reclaimed bytes.</p> </dd> 
<dt><b>reclaim_count</b></dt> 
<dd>(RO, since: 6.11) <p>Monotonically increasing counter of block group reclaim attempts.</p> </dd> 
<dt><b>reclaim_errors</b></dt> 
<dd>(RO, since: 6.11) <p>Monotonically increasing counter of reclaim errors.</p> </dd> 
<dt><b>size_classes</b></dt> 
<dd>(RO, since: 6.3) <p>Numbers of block groups of a given class based on heuristics that measure extent length, age and fragmentation.</p> </dd>
</dl> 
<pre>none 136
small 374
medium 282
large 93
</pre>
<dl> 
<dt><b>total_bytes</b></dt> 
<dd>(RO, since: 3.14) <p>Total bytes.</p> </dd>
</dl><h3>UUID/bdi</h3>
<p>Symlink to the sysfs directory of the backing device info (BDI), which is related to writeback process and infrastructure.</p> <h3>UUID/devices</h3>
<p>Files in <b>/sys/fs/btrfs/UUID/devices</b> directory are symlinks named after device nodes (e.g. <b>sda</b>, <b>dm-0</b>) and pointing to their sysfs directory.</p> <h3>UUID/devinfo</h3>
<p>The directory contains subdirectories named after device ids (numeric values). Each subdirectory has information about the device of the given <i>devid</i>.</p> <h3>UUID/devinfo/DEVID</h3>
<p>Files in <b>/sys/fs/btrfs/UUID/devinfo/DEVID</b> directory are:</p> <dl> 
<dt><b>error_stats</b></dt> 
<dd>(RO, since: 5.14) <p>Show device stats of this device, same as <b>btrfs device stats</b> (<a href="/docs/linux/man/8-btrfs-device/">btrfs-device</a>(8) &lt;&gt;).</p> </dd>
</dl> 
<pre>write_errs 0
read_errs 0
flush_errs 0
corruption_errs 0
generation_errs 0
</pre>
<dl> 
<dt><b>fsid</b></dt> 
<dd>(RO, since: 5.17) <p>Show the fsid which the device belongs to. It can be different than the <b>UUID</b> if it's a seed device.</p> </dd> 
<dt><b>in_fs_metadata</b></dt> 
<dd>(RO, since: 5.6) <p>Show whether we have found the device. Should always be 1, as if this turns to 0, the <b>DEVID</b> directory would get removed automatically.</p> </dd> 
<dt><b>missing</b></dt> 
<dd>(RO, since: 5.6) <p>Show whether the device is considered missing by the kernel module.</p> </dd> 
<dt><b>replace_target</b></dt> 
<dd>(RO, since: 5.6) <p>Show whether the device is the replace target. If no device replace is running, this value is 0.</p> </dd> 
<dt><b>scrub_speed_max</b></dt> 
<dd>(RW, since: 5.14) <p>Show the scrub speed limit for this device. The unit is Bytes/s. 0 means no limit. The value can be set but is not persistent and not preserved beyond mount.</p> </dd> 
<dt><b>writeable</b></dt> 
<dd>(RO, since: 5.6) <p>Show if the device is writeable.</p> </dd>
</dl><h3>UUID/qgroups</h3>
<p>Files in <b>/sys/fs/btrfs/UUID/qgroups/</b> directory are:</p> <dl> 
<dt><b>drop_subtree_threshold</b></dt> 
<dd>(RW, since: 6.1) <p>Show the subtree drop threshold to automatically mark qgroup inconsistent.</p> <p>When dropping large subvolumes with qgroup enabled, there would be a huge load for qgroup accounting. If we have a subtree whose level is larger than or equal to this value, we will not trigger qgroup account at all, but mark qgroup inconsistent to avoid the huge workload.</p> <p>Default value is 3, which means that trees of low height will be accounted properly as this is sufficiently fast. The value was 8 until 6.13 where no subtree drop can trigger qgroup rescan making it less useful.</p> <p>Lower value can reduce qgroup workload, at the cost of extra qgroup rescan to re-calculate the numbers.</p> </dd> 
<dt><b>enabled</b></dt> 
<dd>(RO, since: 6.1) <p>Show if qgroup is enabled. Also, if qgroup is disabled, the <b>qgroups</b> directory will be removed automatically.</p> </dd> 
<dt><b>inconsistent</b></dt> 
<dd>(RO, since: 6.1) <p>Show if the qgroup numbers are inconsistent. If 1, it's recommended to do a qgroup rescan.</p> </dd> 
<dt><b>mode</b></dt> 
<dd>(RO, since: 6.7) <p>Show which quota mode is enabled, can be <i>qgroup</i> for full accounting or <i>squota</i> for simplified accounting.</p> </dd>
</dl><h3>UUID/qgroups/LEVEL_ID</h3>
<p>Files in each <b>/sys/fs/btrfs/UUID/qgroups/LEVEL_ID/</b> directory are:</p> <dl> 
<dt><b>exclusive</b></dt> 
<dd>(RO, since: 5.9) <p>Show the exclusively owned bytes of the qgroup.</p> </dd> 
<dt><b>limit_flags</b></dt> 
<dd>(RO, since: 5.9) <p>Show the numeric value of the limit flags. If 0, means no limit implied.</p> </dd> 
<dt><b>max_exclusive</b></dt> 
<dd>(RO, since: 5.9) <p>Show the limits on exclusively owned bytes.</p> </dd> 
<dt><b>max_referenced</b></dt> 
<dd>(RO, since: 5.9) <p>Show the limits on referenced bytes.</p> </dd> 
<dt><b>referenced</b></dt> 
<dd>(RO, since: 5.9) <p>Show the referenced bytes of the qgroup.</p> </dd> 
<dt><b>rsv_data</b></dt> 
<dd>(RO, since: 5.9) <p>Show the reserved bytes for data.</p> </dd> 
<dt><b>rsv_meta_pertrans</b></dt> 
<dd>(RO, since: 5.9) <p>Show the reserved bytes for per transaction metadata.</p> </dd> 
<dt><b>rsv_meta_prealloc</b></dt> 
<dd>(RO, since: 5.9) <p>Show the reserved bytes for preallocated metadata.</p> </dd>
</dl><h3>UUID/discard</h3>
<p>Files in <b>/sys/fs/btrfs/UUID/discard/</b> directory are:</p> <dl> 
<dt><b>discardable_bytes</b></dt> 
<dd>(RO, since: 6.1) <p>Show amount of bytes that can be discarded in the async discard and nodiscard mode.</p> </dd> 
<dt><b>discardable_extents</b></dt> 
<dd>(RO, since: 6.1) <p>Show number of extents to be discarded in the async discard and nodiscard mode.</p> </dd> 
<dt><b>discard_bitmap_bytes</b></dt> 
<dd>(RO, since: 6.1) <p>Show amount of discarded bytes from data tracked as bitmaps.</p> </dd> 
<dt><b>discard_extent_bytes</b></dt> 
<dd>(RO, since: 6.1) <p>Show amount of discarded extents from data tracked as bitmaps.</p> </dd> 
<dt><b>discard_bytes_saved</b></dt> 
<dd>(RO, since: 6.1) <p>Show the amount of bytes that were reallocated without being discarded.</p> </dd> 
<dt><b>kbps_limit</b></dt> 
<dd>(RW, since: 6.1) <p>Tunable limit of kilobytes per second issued as discard IO in the async discard mode.</p> </dd> 
<dt><b>iops_limit</b></dt> 
<dd>(RW, since: 6.1) <p>Tunable limit of number of discard IO operations to be issued in the async discard mode.</p> </dd> 
<dt><b>max_discard_size</b></dt> 
<dd>(RW, since: 6.1) <p>Tunable limit for size of one IO discard request.</p> </dd>
</dl><h2>FILESYSTEM EXCLUSIVE OPERATIONS</h2>
<p>There are several operations that affect the whole filesystem and cannot be run in parallel. Attempt to start one while another is running will fail (see exceptions below).</p>
<p>Since kernel 5.10 the currently running operation can be obtained from <b>/sys/fs/UUID/exclusive_operation</b> with following values and operations:</p> <ul> <li>balance</li> <li>balance paused (since 5.17)</li> <li>device add</li> <li>device delete</li> <li>device replace</li> <li>resize</li> <li>swapfile activate</li> <li>none</li>
</ul><p>Enqueuing is supported for several btrfs subcommands so they can be started at once and then serialized.</p>
<p>There's an exception when a paused balance allows to start a device add operation as they don't really collide and this can be used to add more space for the balance to finish.</p> <h2>FILESYSTEM LIMITS</h2> <dl> 
<dt><b>maximum file name length</b></dt> 
<dd>255 <p>This limit is imposed by Linux VFS, the structures of BTRFS could store larger file names.</p> </dd> 
<dt><b>maximum symlink target length</b></dt> 
<dd>depends on the <i>nodesize</i> value, for 4KiB it's 3949 bytes, for larger nodesize it's 4095 due to the system limit PATH_MAX <p>The symlink target may not be a valid path, i.e. the path name components can exceed the limits (NAME_MAX), there's no content validation at <a href="/docs/linux/man/3-symlink/">symlink</a>(3) &lt;https://man7.org/linux/man-pages/man3/symlink.3.html&gt; creation.</p> </dd> 
<dt><b>maximum number of inodes</b></dt> 
<dd>264 but depends on the available metadata space as the inodes are created dynamically <p>Each subvolume is an independent namespace of inodes and thus their numbers, so the limit is per subvolume, not for the whole filesystem.</p> </dd> 
<dt><b>inode numbers</b></dt> 
<dd>minimum number: 256 (for subvolumes), regular files and directories: 257, maximum number: (264 - 256) <p>The inode numbers that can be assigned to user created files are from the whole 64bit space except first 256 and last 256 in that range that are reserved for internal b-tree identifiers.</p> </dd> 
<dt><b>maximum file length</b></dt> 
<dd>inherent limit of BTRFS is 264 (16 EiB) but the practical limit of Linux VFS is 263 (8 EiB)</dd> 
<dt><b>maximum number of subvolumes</b></dt> 
<dd>the subvolume ids can go up to 248 but the number of actual subvolumes depends on the available metadata space <p>The space consumed by all subvolume metadata includes bookkeeping of shared extents can be large (MiB, GiB). The range is not the full 64bit range because of qgroups that use the upper 16 bits for another purposes.</p> </dd> 
<dt><b>maximum number of hardlinks of a file in a directory</b></dt> 
<dd>65536 when the <i>extref</i> feature is turned on during mkfs (default), roughly 100 otherwise and depends on file name length that fits into one metadata node</dd> 
<dt><b>minimum filesystem size</b></dt> 
<dd>the minimal size of each device depends on the <i>mixed-bg</i> feature, without that (the default) it's about 109MiB, with mixed-bg it's is 16MiB</dd>
</dl><h2>BOOTLOADER SUPPORT</h2>
<p>GRUB2 (&lt;https://www.gnu.org/software/grub&gt;) has the most advanced support of booting from BTRFS with respect to features.</p>
<p>U-Boot (&lt;https://www.denx.de/wiki/U-Boot/&gt;) has decent support for booting but not all BTRFS features are implemented, check the documentation.</p>
<p>In general, the first 1MiB on each device is unused with the exception of primary superblock that is on the offset 64KiB and spans 4KiB. The rest can be freely used by bootloaders or for other system information. Note that booting from a filesystem on zoned device &lt;&gt; is not supported.</p> <h2>FILE ATTRIBUTES</h2>
<p>The btrfs filesystem supports setting file attributes or flags. Note there are old and new interfaces, with confusing names. The following list should clarify that:</p> <ul> <li><i>attributes</i>: <a href="/docs/linux/man/1-chattr/">chattr</a>(1) &lt;https://man7.org/linux/man-pages/man1/chattr.1.html&gt; or <a href="/docs/linux/man/1-lsattr/">lsattr</a>(1) &lt;https://man7.org/linux/man-pages/man1/lsattr.1.html&gt; utilities (the ioctls are FS_IOC_GETFLAGS and FS_IOC_SETFLAGS), due to the ioctl names the attributes are also called flags</li> <li><i>xflags</i>: to distinguish from the previous, it's extended flags, with tunable bits similar to the attributes but extensible and new bits will be added in the future (the ioctls are FS_IOC_FSGETXATTR and FS_IOC_FSSETXATTR but they are not related to extended attributes that are also called xattrs), there's no standard tool to change the bits, there's support in <a href="/docs/linux/man/8-xfs_io/">xfs_io</a>(8) &lt;https://man7.org/linux/man-pages/man8/xfs_io.8.html&gt; as command <b>xfs_io -c chattr</b></li>
</ul><p>Attributes have constraints associated and not all combinations can be set, the order of setting them also matters. Most attributes apply to files and directories but the semantics may differ. For directories the attribute may only mean to set this attribute to all new files (<i>inheritable</i> in the list below). Some attributes need root privileges to be set.</p> <h3>Attributes</h3> <dl> 
<dt><b>a</b></dt> 
<dd>(file, dir, root) <i>append only</i>, new writes are always written at the end of the file</dd> 
<dt><b>A</b></dt> 
<dd>(file, dir) <i>no atime updates</i></dd> 
<dt><b>c</b></dt> 
<dd>(file, dir, inherited) <i>compress data</i>, all data written after this attribute is set will be compressed. Please note that compression is also affected by the mount options or the parent directory attributes. <p>When set on a directory, all newly created files will inherit this attribute. This attribute cannot be set with 'm' at the same time.</p> </dd> 
<dt><b>C</b></dt> 
<dd>(file, dir, inherited) <i>no copy-on-write</i>, file data modifications are done in-place <p>When set on a directory, all newly created files will inherit this attribute.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Due to implementation limitations, this flag can be set/unset only on empty files.</p><dl> 
<dt><b>d</b></dt> 
<dd>(file) <i>no dump</i>, makes sense with 3rd party tools like <a href="/docs/linux/man/8-dump/">dump</a>(8) &lt;https://man7.org/linux/man-pages/man8/dump.8.html&gt;, on BTRFS the attribute can be set/unset but no other special handling is done</dd> 
<dt><b>D</b></dt> 
<dd>(dir) <i>synchronous directory updates</i>, for more details search <a href="/docs/linux/man/2-open/">open</a>(2) &lt;https://man7.org/linux/man-pages/man2/open.2.html&gt; for <i>O_SYNC</i> and <i>O_DSYNC</i></dd> 
<dt><b>i</b></dt> 
<dd>(file, dir, root) <i>immutable</i>, no file data and metadata changes allowed even to the root user as long as this attribute is set (obviously the exception is unsetting the attribute)</dd> 
<dt><b>m</b></dt> 
<dd>(file, dir) <i>no compression</i>, permanently turn off compression on the given file. Any compression mount options will not affect this file. (<a href="/docs/linux/man/1-chattr/">chattr</a>(1) &lt;https://man7.org/linux/man-pages/man1/chattr.1.html&gt; support added in 1.46.2) <p>When set on a directory, all newly created files will inherit this attribute. This attribute cannot be set with <i>c</i> at the same time.</p> </dd> 
<dt><b>S</b></dt> 
<dd>(file) <i>synchronous updates</i>, for more details search <a href="/docs/linux/man/2-open/">open</a>(2) &lt;https://man7.org/linux/man-pages/man2/open.2.html&gt; for <i>O_SYNC</i> and <i>O_DSYNC</i></dd> 
<dt><b>V</b></dt> 
<dd>(file, read-only) <i>fs-verity enabled</i> on the file</dd>
</dl><p>No other attributes are supported. For the complete list please refer to the <a href="/docs/linux/man/1-chattr/">chattr</a>(1) &lt;https://man7.org/linux/man-pages/man1/chattr.1.html&gt; manual page.</p> <h3>XFLAGS</h3>
<p>There's an overlap of letters assigned to the bits with the attributes, this list refers to what <a href="/docs/linux/man/8-xfs_io/">xfs_io</a>(8) &lt;https://man7.org/linux/man-pages/man8/xfs_io.8.html&gt; provides:</p> <dl> 
<dt><b>i</b></dt> 
<dd><i>immutable</i>, same as the attribute</dd> 
<dt><b>a</b></dt> 
<dd><i>append only</i>, same as the attribute</dd> 
<dt><b>s</b></dt> 
<dd><i>synchronous updates</i>, same as the attribute <i>S</i></dd> 
<dt><b>A</b></dt> 
<dd><i>no atime updates</i>, same as the attribute</dd> 
<dt><b>d</b></dt> 
<dd><i>no dump</i>, same as the attribute</dd>
</dl><h2>ZONED MODE</h2>
<p>Since version 5.12 btrfs supports so called <i>zoned mode</i>. This is a special on-disk format and allocation/write strategy that's friendly to zoned devices. In short, a device is partitioned into fixed-size zones and each zone can be updated by append-only manner, or reset. As btrfs has no fixed data structures, except the super blocks, the zoned mode only requires block placement that follows the device constraints. You can learn about the whole architecture at &lt;https://zonedstorage.io&gt; .</p>
<p>The devices are also called SMR/ZBC/ZNS, in <i>host-managed</i> mode. Note that there are devices that appear as non-zoned but actually are, this is <i>drive-managed</i> and using zoned mode won't help.</p>
<p>The zone size depends on the device, typical sizes are 256MiB or 1GiB. In general it must be a power of two. Emulated zoned devices like <i>null_blk</i> allow to set various zone sizes.</p> <h3>Requirements, limitations</h3> <ul> <li>all devices must have the same zone size</li> <li>maximum zone size is 8GiB</li> <li>minimum zone size is 4MiB</li> <li>mixing zoned and non-zoned devices is possible, the zone writes are emulated, but this is namely for testing</li> <li>the super block is handled in a special way and is at different locations than on a non-zoned filesystem:</li>
</ul> <ul> <li>primary: 0B (and the next two zones)</li> <li>secondary: 512GiB (and the next two zones)</li> <li>tertiary: 4TiB (4096GiB, and the next two zones)</li>
</ul>
<h3>Incompatible features</h3>
<p>The main constraint of the zoned devices is lack of in-place update of the data. This is inherently incompatible with some features:</p> <ul> <li>NODATACOW - overwrite in-place, cannot create such files</li> <li>fallocate - preallocating space for in-place first write</li> <li>mixed-bg - unordered writes to data and metadata, fixing that means using separate data and metadata block groups</li> <li>booting - the zone at offset 0 contains superblock, resetting the zone would destroy the bootloader data</li>
</ul><p>Initial support lacks some features but they're planned:</p> <ul> <li>only single (data, metadata) and DUP (metadata) profile is supported</li> <li>fstrim - due to dependency on free space cache v1</li>
</ul><h3>Super block</h3>
<p>As said above, super block is handled in a special way. In order to be crash safe, at least one zone in a known location must contain a valid superblock. This is implemented as a ring buffer in two consecutive zones, starting from known offsets 0B, 512GiB and 4TiB.</p>
<p>The values are different than on non-zoned devices. Each new super block is appended to the end of the zone, once it's filled, the zone is reset and writes continue to the next one. Looking up the latest super block needs to read offsets of both zones and determine the last written version.</p>
<p>The amount of space reserved for super block depends on the zone size. The secondary and tertiary copies are at distant offsets as the capacity of the devices is expected to be large, tens of terabytes. Maximum zone size supported is 8GiB, which would mean that e.g. offset 0-16GiB would be reserved just for the super block on a hypothetical device of that zone size. This is wasteful but required to guarantee crash safety.</p> <h3>Zone reclaim, garbage collection</h3>
<p>As the zones are append-only, overwriting data or COW changes in metadata make parts of the zones used but not connected to the filesystem structures. This makes the space unusable and grows over time. Once the ratio hits a (configurable) threshold a background reclaim process is started and relocates the remaining blocks in use to a new zone. The old one is reset and can be used again.</p>
<p>This process may take some time depending on other background work or amount of new data written. It is possible to hit an intermittent ENOSPC. Some devices also limit number of active zones.</p> <h3>Devices</h3> <h3>Real hardware</h3>
<p>The WD Ultrastar series 600 advertises HM-SMR, i.e. the host-managed zoned mode. There are two more: DA (device managed, no zoned information exported to the system), HA (host aware, can be used as regular disk but zoned writes improve performance). There are not many devices available at the moment, the information about exact zoned mode is hard to find, check data sheets or community sources gathering information from real devices.</p>
<p>Note: zoned mode won't work with DM-SMR disks.</p> <dl> 
<dt>•</dt> 
<dd>Ultrastar® DC ZN540 NVMe ZNS SSD (product brief &lt;https://documents.westerndigital.com/content/dam/doc-library/en_us/assets/public/western-digital/collateral/product-brief/product-brief-ultrastar-dc-zn540.pdf&gt;)</dd>
</dl><h3>Emulated: null_blk</h3>
<p>The driver <i>null_blk</i> provides memory backed device and is suitable for testing. There are some quirks setting up the devices. The module must be loaded with <i>nr_devices=0</i> or the numbering of device nodes will be offset. The <i>configfs</i> must be mounted at <i>/sys/kernel/config</i> and the administration of the null_blk devices is done in <i>/sys/kernel/config/nullb</i>. The device nodes are named like <b>/dev/nullb0</b> and are numbered sequentially. NOTE: the device name may be different than the named directory in sysfs!</p>
<p>Setup:</p> 
<pre>modprobe configfs
modprobe null_blk nr_devices=0
</pre>
<p>Create a device <i>mydev</i>, assuming no other previously created devices, size is 2048MiB, zone size 256MiB. There are more tunable parameters, this is a minimal example taking defaults:</p> 
<pre>cd /sys/kernel/config/nullb/
mkdir mydev
cd mydev
echo 2048 &gt; size
echo 1 &gt; zoned
echo 1 &gt; memory_backed
echo 256 &gt; zone_size
echo 1 &gt; power
</pre>
<p>This will create a device <b>/dev/nullb0</b> and the value of file <i>index</i> will match the ending number of the device node.</p>
<p>Remove the device:</p> 
<pre>rmdir /sys/kernel/config/nullb/mydev
</pre>
<p>Then continue with <b>mkfs.btrfs /dev/nullb0</b>, the zoned mode is auto-detected.</p>
<p>For convenience, there's a script wrapping the basic null_blk management operations &lt;https://github.com/kdave/nullb.git&gt;, the above commands become:</p> 
<pre>nullb setup
nullb create -s 2g -z 256
mkfs.btrfs /dev/nullb0
...
nullb rm nullb0
</pre>
<h3>Emulated: TCMU runner</h3>
<p>TCMU is a framework to emulate SCSI devices in userspace, providing various backends for the storage, with zoned support as well. A file-backed zoned device can provide more options for larger storage and zone size. Please follow the instructions at &lt;https://zonedstorage.io/projects/tcmu-runner/&gt; .</p> <h3>Compatibility, incompatibility</h3> <ul> <li>the feature sets an incompat bit and requires new kernel to access the filesystem (for both read and write)</li> <li>superblock needs to be handled in a special way, there are still 3 copies but at different offsets (0, 512GiB, 4TiB) and the 2 consecutive zones are a ring buffer of the superblocks, finding the latest one needs reading it from the write pointer or do a full scan of the zones</li> <li>mixing zoned and non zoned devices is possible (zones are emulated) but is recommended only for testing</li> <li>mixing zoned devices with different zone sizes is not possible</li> <li>zone sizes must be power of two, zone sizes of real devices are e.g. 256MiB or 1GiB, larger size is expected, maximum zone size supported by btrfs is 8GiB</li>
</ul><h3>Status, stability, reporting bugs</h3>
<p>The zoned mode has been released in 5.12 and there are still some rough edges and corner cases one can hit during testing. Please report bugs to &lt;https://github.com/naota/linux/issues/&gt; .</p> <h3>References</h3> <dl> 
<dt>•</dt> 
<dd>&lt;https://zonedstorage.io&gt;</dd>
</dl> <ul> <li>&lt;https://zonedstorage.io/projects/libzbc/&gt; -- <i>libzbc</i> is library and set of tools to directly manipulate devices with ZBC/ZAC support</li> <li>&lt;https://zonedstorage.io/projects/libzbd/&gt; -- <i>libzbd</i> uses the kernel provided zoned block device interface based on the ioctl() system calls</li>
</ul>
<ul> <li>&lt;https://hddscan.com/blog/2020/hdd-wd-smr.html&gt; -- some details about exact device types</li> <li>&lt;https://lwn.net/Articles/853308/&gt; -- <i>Btrfs on zoned block devices</i></li> <li>&lt;https://www.usenix.org/conference/vault20/presentation/bjorling&gt; -- Zone Append: A New Way of Writing to Zoned Storage</li>
</ul><h2>CONTROL DEVICE</h2>
<p>There's a character special device <b>/dev/btrfs-control</b> with major and minor numbers 10 and 234 (the device can be found under the <i>misc</i> category).</p> 
<pre>$ ls -l /dev/btrfs-control
crw------- 1 root root 10, 234 Jan  1 12:00 /dev/btrfs-control
</pre>
<p>The device accepts some ioctl calls that can perform following actions on the filesystem module:</p> <ul> <li>scan devices for btrfs filesystem (i.e. to let multi-device filesystems mount automatically) and register them with the kernel module</li> <li>similar to scan, but also wait until the device scanning process is finished for a given filesystem</li> <li>get the supported features (can be also found under <b>/sys/fs/btrfs/features</b>)</li>
</ul><p>The device is created when btrfs is initialized, either as a module or a built-in functionality and makes sense only in connection with that. Running e.g. mkfs without the module loaded will not register the device and will probably warn about that.</p>
<p>In rare cases when the module is loaded but the device is not present (most likely accidentally deleted), it's possible to recreate it by</p> 
<pre># mknod --mode=600 /dev/btrfs-control c 10 234
</pre>
<p>or (since 5.11) by a convenience command</p> 
<pre># btrfs rescue create-control-device
</pre>
<p>The control device is not strictly required but the device scanning will not work and a workaround would need to be used to mount a multi-device filesystem. The mount option <i>device</i> can trigger the device scanning during mount, see also <b>btrfs device scan</b>.</p> <h2>FILESYSTEM WITH MULTIPLE PROFILES</h2>
<p>It is possible that a btrfs filesystem contains multiple block group profiles of the same type. This could happen when a profile conversion using balance filters is interrupted (see <a href="/docs/linux/man/8-btrfs-balance/">btrfs-balance</a>(8) &lt;&gt;). Some <b>btrfs</b> commands perform a test to detect this kind of condition and print a warning like this:</p> 
<pre>WARNING: Multiple block group profiles detected, see 'man btrfs(5)'.
WARNING:   Data: single, raid1
WARNING:   Metadata: single, raid1
</pre>
<p>The corresponding output of <b>btrfs filesystem df</b> might look like:</p> 
<pre>WARNING: Multiple block group profiles detected, see 'man btrfs(5)'.
WARNING:   Data: single, raid1
WARNING:   Metadata: single, raid1
Data, RAID1: total=832.00MiB, used=0.00B
Data, single: total=1.63GiB, used=0.00B
System, single: total=4.00MiB, used=16.00KiB
Metadata, single: total=8.00MiB, used=112.00KiB
Metadata, RAID1: total=64.00MiB, used=32.00KiB
GlobalReserve, single: total=16.25MiB, used=0.00B
</pre>
<p>There's more than one line for type <i>Data</i> and <i>Metadata</i>, while the profiles are <i>single</i> and <i>RAID1</i>.</p>
<p>This state of the filesystem OK but most likely needs the user/administrator to take an action and finish the interrupted tasks. This cannot be easily done automatically, also the user knows the expected final profiles.</p>
<p>In the example above, the filesystem started as a single device and <i>single</i> block group profile. Then another device was added, followed by balance with <i>convert=raid1</i> but for some reason hasn't finished. Restarting the balance with <i>convert=raid1</i> will continue and end up with filesystem with all block group profiles <i>RAID1</i>.</p>
<p><b>Note:</b></p> <p>If you're familiar with balance filters, you can use <i>convert=raid1,profiles=single,soft</i>, which will take only the unconverted <i>single</i> profiles and convert them to <i>raid1</i>. This may speed up the conversion as it would not try to rewrite the already convert <i>raid1</i> profiles.</p><p>Having just one profile is desired as this also clearly defines the profile of newly allocated block groups, otherwise this depends on internal allocation policy. When there are multiple profiles present, the order of selection is RAID56, RAID10, RAID1, RAID0 as long as the device number constraints are satisfied.</p>
<p>Commands that print the warning were chosen so they're brought to user attention when the filesystem state is being changed in that regard. This is: <b>device add</b>, <b>device delete</b>, <b>balance cancel</b>, <b>balance pause</b>. Commands that report space usage: <b>filesystem df</b>, <b>device usage</b>. The command <b>filesystem usage</b> provides a line in the overall summary:</p> 
<pre>Multiple profiles:                 yes (data, metadata)
</pre>
<h2>SEEDING DEVICE</h2>
<p>The COW mechanism and multiple devices under one hood enable an interesting concept, called a seeding device: extending a read-only filesystem on a device with another device that captures all writes. For example imagine an immutable golden image of an operating system enhanced with another device that allows to use the data from the golden image and normal operation. This idea originated on CD-ROMs with base OS and allowing to use them for live systems, but this became obsolete. There are technologies providing similar functionality, like unionmount &lt;https://en.wikipedia.org/wiki/Union_mount&gt;, overlayfs &lt;https://en.wikipedia.org/wiki/OverlayFS&gt; or qcow2 &lt;https://en.wikipedia.org/wiki/Qcow#qcow2&gt; image snapshot.</p>
<p>The seeding device starts as a normal filesystem, once the contents is ready, <b>btrfstune -S 1</b> is used to flag it as a seeding device. Mounting such device will not allow any writes, except adding a new device by <b>btrfs device add</b>. Then the filesystem can be remounted as read-write.</p>
<p>Given that the filesystem on the seeding device is always recognized as read-only, it can be used to seed multiple filesystems from one device at the same time. The UUID that is normally attached to a device is automatically changed to a random UUID on each mount.</p>
<p><b>Note:</b></p> <p>Before v6.17 kernel, a seed device could have been mounted independently along with sprouted filesystems. But since 6.17 kernel, a seed device can only be mounted either through a sprouted filesystem, or the seed device itself, not both at the same time.</p><p>This is to ensure a block device to have only a single filesystem bound to it, so that runtime device missing events can be properly handled.</p>
<p>Once the seeding device is mounted, it needs the writable device. After adding it, unmounting and mounting with <b>umount /path; mount /dev/writable</b> <b>/path</b> or remounting read-write with <b>remount -o remount,rw</b> makes the filesystem at <b>/path</b> ready for use.</p>
<p><b>Note:</b></p> <p>There was a known bug with using remount to make the mount writeable: remount will leave the filesystem in a state where it is unable to clean deleted snapshots, so it will leak space until it is unmounted and mounted properly.</p><p>That bug has been fixed in 5.11 and newer kernels.</p>
<p>Furthermore, deleting the seeding device from the filesystem can turn it into a normal filesystem, provided that the writable device can also contain all the data from the seeding device.</p>
<p>The seeding device flag can be cleared again by <b>btrfstune -f -S 0</b>, e.g. allowing to update with newer data but please note that this will invalidate all existing filesystems that use this particular seeding device. This works for some use cases, not for others, and the forcing flag to the command is mandatory to avoid accidental mistakes.</p>
<p>Example how to create and use one seeding device:</p> 
<pre># mkfs.btrfs /dev/sda
# mount /dev/sda /mnt/mnt1
... fill mnt1 with data
# umount /mnt/mnt1
# btrfstune -S 1 /dev/sda
# mount /dev/sda /mnt/mnt1
# btrfs device add /dev/sdb /mnt/mnt1
# umount /mnt/mnt1
# mount /dev/sdb /mnt/mnt1
... /mnt/mnt1 is now writable
</pre>
<p>Now <b>/mnt/mnt1</b> can be used normally. The device <b>/dev/sda</b> can be mounted again with a another writable device:</p> 
<pre># mount /dev/sda /mnt/mnt2
# btrfs device add /dev/sdc /mnt/mnt2
# umount /mnt/mnt2
# mount /dev/sdc /mnt/mnt2
... /mnt/mnt2 is now writable
</pre>
<p>The writable device (file:<i>/dev/sdb</i>) can be decoupled from the seeding device and used independently:</p> 
<pre># btrfs device delete /dev/sda /mnt/mnt1
</pre>
<p>As the contents originated in the seeding device, it's possible to turn <b>/dev/sdb</b> to a seeding device again and repeat the whole process.</p>
<p>A few things to note:</p> <ul> <li>it's recommended to use only single device for the seeding device, it works for multiple devices but the <i>single</i> profile must be used in order to make the seeding device deletion work</li> <li>block group profiles <i>single</i> and <i>dup</i> support the use cases above</li> <li>the label is copied from the seeding device and can be changed by <b>btrfs filesystem label</b></li> <li>each new mount of the seeding device gets a new random UUID</li> <li><b>umount /path; mount /dev/writable /path</b> can be replaced with <b>mount -o remount,rw /path</b> but it won't reclaim space of deleted subvolumes until the seeding device is mounted read-write again before making it seeding again</li>
</ul><h3>Chained seeding devices</h3>
<p>Though it's not recommended and is rather an obscure and untested use case, chaining seeding devices is possible. In the first example, the writable device <b>/dev/sdb</b> can be turned onto another seeding device again, depending on the unchanged seeding device <b>/dev/sda</b>. Then using <b>/dev/sdb</b> as the primary seeding device it can be extended with another writable device, say <b>/dev/sdd</b>, and it continues as before as a simple tree structure on devices.</p> 
<pre># mkfs.btrfs /dev/sda
# mount /dev/sda /mnt/mnt1
... fill mnt1 with data
# umount /mnt/mnt1
# btrfstune -S 1 /dev/sda
# mount /dev/sda /mnt/mnt1
# btrfs device add /dev/sdb /mnt/mnt1
# mount -o remount,rw /mnt/mnt1
... /mnt/mnt1 is now writable
# umount /mnt/mnt1
# btrfstune -S 1 /dev/sdb
# mount /dev/sdb /mnt/mnt1
# btrfs device add /dev/sdc /mnt
# mount -o remount,rw /mnt/mnt1
... /mnt/mnt1 is now writable
# umount /mnt/mnt1
</pre>
<p>As a result we have:</p> <ul> <li><i>sda</i> is a single seeding device, with its initial contents</li> <li><i>sdb</i> is a seeding device but requires <i>sda</i>, the contents are from the time when <i>sdb</i> is made seeding, i.e. contents of <i>sda</i> with any later changes</li> <li><i>sdc</i> last writable, can be made a seeding one the same way as was <i>sdb</i>, preserving its contents and depending on <i>sda</i> and <i>sdb</i></li>
</ul><p>As long as the seeding devices are unmodified and available, they can be used to start another branch.</p> <h2>RAID56 STATUS AND RECOMMENDED PRACTICES</h2>
<p>The RAID56 feature provides striping and parity over several devices, same as the traditional RAID5/6. There are some implementation and design deficiencies that make it unreliable for some corner cases and the feature <b>should not be</b> <b>used in production, only for evaluation or testing</b>. The power failure safety for metadata with RAID56 is not 100%.</p> <h3>Metadata</h3>
<p>Do not use <i>raid5</i> nor <i>raid6</i> for metadata. Use <i>raid1</i> or <i>raid1c3</i> respectively.</p>
<p>The substitute profiles provide the same guarantees against loss of 1 or 2 devices, and in some respect can be an improvement. Recovering from one missing device will only need to access the remaining 1st or 2nd copy, that in general may be stored on some other devices due to the way RAID1 works on btrfs, unlike on a striped profile (similar to <i>raid0</i>) that would need all devices all the time.</p>
<p>The space allocation pattern and consumption is different (e.g. on N devices): for <i>raid5</i> as an example, a 1GiB chunk is reserved on each device, while with <i>raid1</i> there's each 1GiB chunk stored on 2 devices. The consumption of each 1GiB of used metadata is then <i>N * 1GiB</i> for vs <i>2 * 1GiB</i>. Using <i>raid1</i> is also more convenient for balancing/converting to other profile due to lower requirement on the available chunk space.</p> <h3>Missing/incomplete support</h3>
<p>When RAID56 is on the same filesystem with different raid profiles, the space reporting is inaccurate, e.g. <b>df</b>, <b>btrfs filesystem df</b> or <b>btrfs filesystem usage</b>. When there's only a one profile per block group type (e.g. RAID5 for data) the reporting is accurate.</p>
<p>When scrub is started on a RAID56 filesystem, it's started on all devices that degrade the performance. The workaround is to start it on each device separately. Due to that the device stats may not match the actual state and some errors might get reported multiple times.</p>
<p>The <i>write hole</i> problem. An unclean shutdown could leave a partially written stripe in a state where the some stripe ranges and the parity are from the old writes and some are new. The information which is which is not tracked. Write journal is not implemented. Alternatively a full read-modify-write would make sure that a full stripe is always written, avoiding the write hole completely, but performance in that case turned out to be too bad for use.</p>
<p>The striping happens on all available devices (at the time the chunks were allocated), so in case a new device is added it may not be utilized immediately and would require a rebalance. A fixed configured stripe width is not implemented.</p> <h2>GLOSSARY</h2>
<p>Terms in <i>italics</i> also appear in this glossary.</p> <dl> 
<dt><b>allocator</b></dt> 
<dd>Usually <i>allocator</i> means the <i>block</i> allocator, i.e. the logic inside the filesystem which decides where to place newly allocated blocks in order to maintain several constraints (like data locality, low fragmentation). <p>In btrfs, allocator may also refer to <i>chunk</i> allocator, i.e. the logic behind placing chunks on devices.</p> </dd> 
<dt><b>balance</b></dt> 
<dd>An operation that can be done to a btrfs filesystem, for example through <b>btrfs balance /path</b>. A balance passes all data in the filesystem through the <i>allocator</i> again. It is primarily intended to rebalance the data in the filesystem across the <i>devices</i> when a device is added or removed. A balance will regenerate missing copies for the redundant <i>RAID</i> levels, if a device has failed. As of Linux kernel 3.3, a balance operation can be made selective about which parts of the filesystem are rewritten using filters &lt;#man-balance-filters&gt;.</dd> 
<dt><b>barrier</b></dt> 
<dd>An instruction to the underlying hardware to ensure that everything before the barrier is physically written to permanent storage before anything after it. Used in btrfs's <i>copy on write</i> approach to ensure filesystem consistency.</dd> 
<dt><b>block</b></dt> 
<dd>A single physically and logically contiguous piece of storage on a device, of size e.g. 4K. In some contexts also referred to as <i>sector</i>, though the term <i>block</i> is preferred.</dd> 
<dt><b>block group</b></dt> 
<dd>The unit of allocation of space in btrfs. A block group is laid out on the disk by the btrfs <i>allocator</i>, and will consist of one or more <i>chunks</i>, each stored on a different <i>device</i>. The number of chunks used in a block group will depend on its <i>RAID</i> level.</dd> 
<dt><b>B-tree</b></dt> 
<dd>The fundamental storage data structure used in btrfs. Except for the <i>superblocks</i>, all of btrfs <i>metadata</i> is stored in one of several B-trees on disk. B-trees store key/item pairs. While the same code is used to implement all of the B-trees, there are a few different categories of B-tree. The name <i>btrfs</i> refers to its use of B-trees.</dd> 
<dt><b>btrfsck, fsck, btrfs-check</b></dt> 
<dd>Tool in <i>btrfs-progs</i> that checks an unmounted filesystem (<i>offline</i>) and reports on any errors in the filesystem structures it finds. By default the tool runs in read-only mode as fixing errors is potentially dangerous. See also <i>scrub</i>.</dd> 
<dt><b>btrfs-progs</b></dt> 
<dd>User mode tools to manage btrfs-specific features. Maintained at &lt;http://github.com/kdave/btrfs-progs.git&gt; . The main frontend to btrfs features is the standalone tool <i>btrfs</i>, although other tools such as <i>mkfs.btrfs</i> and <i>btrfstune</i> are also part of btrfs-progs.</dd> 
<dt><b>chunk</b></dt> 
<dd>A part of a <i>block group</i>. Chunks are either 1 GiB in size (for data) or 256 MiB (for <i>metadata</i>), depending on the overall filesystem size.</dd> 
<dt><b>chunk tree</b></dt> 
<dd>A layer that keeps information about mapping between physical and logical block addresses. It's stored within the <i>system</i> group.</dd> 
<dt><b>cleaner</b></dt> 
<dd>Usually referred to in context of deleted subvolumes. It's a background process that removes the actual data once a subvolume has been deleted. Cleaning can involve lots of IO and CPU activity depending on the fragmentation and amount of shared data with other subvolumes. <p>The cleaner kernel thread also processes defragmentation triggered by the <i>autodefrag</i> mount option, removing of empty blocks groups and some other finalization tasks.</p> </dd> 
<dt><b>copy-on-write, COW</b></dt> 
<dd>Also known as <i>COW</i>. The method that btrfs uses for modifying data. Instead of directly overwriting data in place, btrfs takes a copy of the data, alters it, and then writes the modified data back to a different (unused) location on the disk. It then updates the <i>metadata</i> to reflect the new location of the data. In order to update the metadata, the affected metadata blocks are also treated in the same way. In COW filesystems, files tend to fragment as they are modified. Copy-on-write is also used in the implementation of <i>snapshots</i> and <i>reflink copies</i>. A copy-on-write filesystem is, in theory, <i>always</i> consistent, provided the underlying hardware supports <i>barriers</i>.</dd> 
<dt><b>default subvolume</b></dt> 
<dd>The <i>subvolume</i> in a btrfs filesystem which is mounted when mounting the filesystem without using the <b>subvol=</b> mount option.</dd> 
<dt><b>device</b></dt> 
<dd>A Linux block device, e.g. a whole disk, partition, LVM logical volume, loopback device, or network block device. A btrfs filesystem can reside on one or more devices.</dd> 
<dt><b>df</b></dt> 
<dd>A standard Unix tool for reporting the amount of space used and free in a filesystem. The standard tool does not give accurate results, but the <i>btrfs</i> command from <i>btrfs-progs</i> has an implementation of <i>df</i> which shows space available in more detail. See the [[FAQ#Why_does_df_show_incorrect_free_space_for_my_RAID_volume.3F|FAQ]] for a more detailed explanation of btrfs free space accounting.</dd> 
<dt><b>DUP</b></dt> 
<dd>A form of &quot;<i>RAID</i>&quot; which stores two copies of each piece of data on the same <i>device</i>. This is similar to <i>RAID1</i>, and protects against <i>block</i>-level errors on the device, but does not provide any guarantees if the entire device fails. By default, btrfs uses <i>DUP</i> profile for metadata on single device filesystem.s</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>Error code returned by the OS to a user program when the filesystem cannot allocate enough data to fulfill the user request. In most filesystems, it indicates there is no free space available in the filesystem. Due to the additional space requirements from btrfs's <i>COW</i> behaviour, btrfs can sometimes return ENOSPC when there is apparently (in terms of <i>df</i>) a large amount of space free. This is effectively a bug in btrfs, and (if it is repeatable), using the mount option <b>enospc_debug</b> may give a report that will help the btrfs developers. See the [[FAQ#if_your_device_is_large_.28.3E16GiB.29|FAQ entry]] on free space.</dd> 
<dt><b>extent</b></dt> 
<dd>Contiguous sequence of bytes on disk that holds file data. It's a compact representation that tracks the start and length of the byte range, so the logic behind allocating blocks (<i>delayed allocation</i>) strives for maximizing the length before writing the extents to the devices.</dd> 
<dt><b>extent buffer</b></dt> 
<dd>An abstraction of a <i>b-tree</i> metadata block storing item keys and item data. The underlying related structures are physical device block and a CPU memory page.</dd> 
<dt><b>fallocate</b></dt> 
<dd>Command line tool in util-linux, and a syscall, that reserves space in the filesystem for a file, without actually writing any file data to the filesystem. First data write will turn the preallocated extents into regular ones. See <a href="/docs/linux/man/1-fallocate/">fallocate</a>(1) &lt;https://man7.org/linux/man-pages/man1/fallocate.1.html&gt; and <a href="/docs/linux/man/2-fallocate/">fallocate</a>(2) &lt;https://man7.org/linux/man-pages/man2/fallocate.2.html&gt; manual pages for more details.</dd> 
<dt><b>filefrag</b></dt> 
<dd>A tool to show the number of extents in a file, and hence the amount of fragmentation in the file. It is usually part of the e2fsprogs package on most Linux distributions. While initially developed for the ext2 filesystem, it works on Btrfs as well. It uses the <i>FIEMAP</i> ioctl.</dd> 
<dt><b>free space cache</b></dt> 
<dd>Also known as &quot;space cache v1&quot;. A separate cache tracking free space as btrfs only tracks the allocated space. The free space is by definition any hole between allocated ranges. Finding the free ranges can be I/O intensive so the cache stores a condensed representation of it. It is updated every <i>transaction</i> commit. <p>The v1 free space cache has been superseded by free space tree.</p> </dd> 
<dt><b>free space tree</b></dt> 
<dd>Successor of <i>free space cache</i>, also known as &quot;space cache v2&quot; and now default. The free space is tracked in a better way and using COW unlike a custom mechanism of v1.</dd> 
<dt><b>fsync</b></dt> 
<dd>On Unix and Unix-like operating systems (of which Linux is the latter), the <a href="/docs/linux/man/2-fsync/">fsync</a>(2) &lt;https://man7.org/linux/man-pages/man2/fsync.2.html&gt; system call causes all buffered file descriptor related data changes to be flushed to the underlying block device. When a file is modified on a modern operating system the changes are generally not written to the disk immediately but rather those changes are buffered in memory for performance reasons, calling <a href="/docs/linux/man/2-fsync/">fsync</a>(2) &lt;https://man7.org/linux/man-pages/man2/fsync.2.html&gt; causes any in-memory changes to be written to disk.</dd> 
<dt><b>generation</b></dt> 
<dd>An internal counter which updates for each <i>transaction</i>. When a <i>metadata</i> block is written (using <i>copy on write</i>), current generation is stored in the block, so that blocks which are too new (and hence possibly inconsistent) can be identified.</dd> 
<dt><b>key</b></dt> 
<dd>A fixed sized tuple used to identify and sort items in a <i>B-tree</i>. The key is broken up into 3 parts: <i>objectid</i>, <i>type</i>, and <i>offset</i>. The <i>type</i> field indicates how each of the other two fields should be used, and what to expect to find in the item.</dd> 
<dt><b>item</b></dt> 
<dd>A variable sized structure stored in B-tree leaves. Items hold different types of data depending on key type.</dd> 
<dt><b>log tree</b></dt> 
<dd>A b-tree that temporarily tracks ongoing metadata updates until a full transaction commit is done. It's a performance optimization of <i>fsync</i>. The log tracked in the tree are replayed if the filesystem is not unmounted cleanly.</dd> 
<dt><b>metadata</b></dt> 
<dd>Data about data. In btrfs, this includes all of the internal data structures of the filesystem, including directory structures, filenames, file permissions, checksums, and the location of each file's <i>extents</i>. All btrfs metadata is stored in <i>B-trees</i>.</dd> 
<dt><b>mkfs.btrfs</b></dt> 
<dd>The tool (from <i>btrfs-progs</i>) to create a btrfs filesystem.</dd> 
<dt><b>offline</b></dt> 
<dd>A filesystem which is not mounted is offline. Some tools (e.g. <i>btrfsck</i>) will only work on offline filesystems. Compare <i>online</i>.</dd> 
<dt><b>online</b></dt> 
<dd>A filesystem which is mounted is online. Most btrfs tools will only work on online filesystems. Compare <i>offline</i>.</dd> 
<dt><b>orphan</b></dt> 
<dd>A file that's still in use (opened by a running process) but all directory entries of that file have been removed.</dd> 
<dt><b>RAID</b></dt> 
<dd>A class of different methods for writing some additional redundant data across multiple <i>devices</i> so that if one device fails, the missing data can be reconstructed from the remaining ones. See <i>RAID0</i>, <i>RAID1</i>, <i>RAID5</i>, <i>RAID6</i>, <i>RAID10</i>, <i>DUP</i> and <i>single</i>. Traditional RAID methods operate across multiple devices of equal size, whereas btrfs' RAID implementation works inside <i>block</i> <i>groups</i>.</dd> 
<dt><b>RAID0</b></dt> 
<dd>A form of <i>RAID</i> which provides no guarantees of error recovery, but stripes a single copy of data across multiple devices for performance purposes. The stripe size is fixed to 64KB for now.</dd> 
<dt><b>RAID1, RAID1C3, RAID1C4</b></dt> 
<dd>A form of <i>RAID</i> which stores two/three/four complete copies of each piece of data. Each copy is stored on a different <i>device</i>. btrfs requires a minimum of two devices to use RAID-1 or three/four respectively. This is the default block group profile for btrfs's <i>metadata</i> on more than one device.</dd> 
<dt><b>RAID5</b></dt> 
<dd>A form of <i>RAID</i> which stripes a single copy of data across multiple <i>devices</i>, including one device's worth of additional parity data. Can be used to recover from a single device failure.</dd> 
<dt><b>RAID6</b></dt> 
<dd>A form of <i>RAID</i> which stripes a single copy of data across multiple <i>devices</i>, including two device's worth of additional parity data. Can be used to recover from the failure of two devices.</dd> 
<dt><b>RAID10</b></dt> 
<dd>A form of <i>RAID</i> which stores two complete copies of each piece of data, and also stripes each copy across multiple devices for performance.</dd> 
<dt><b>reflink</b></dt> 
<dd>Commonly used as a reference to a shallow copy of file extents that share the extents until the first change. Reflinked files (e.g. by the <b>cp</b>) are different files but point to the same extents, any change will be detected and new copy of the data created, keeping the files independent. Related to that is extent range cloning, that works on a range of a file.</dd> 
<dt><b>relocation</b></dt> 
<dd>The process of moving block groups within the filesystem while maintaining full filesystem integrity and consistency. This functionality is underlying <i>balance</i> and <i>device</i> removing features.</dd> 
<dt><b>scrub &lt;&gt;</b></dt> 
<dd>An <i>online</i> filesystem checking tool. Reads all the data and metadata on the filesystem, verifies <i>checksums</i> and eventually uses redundant copies from <i>RAID</i> or <i>DUP</i> repair any corrupt data/metadata.</dd> 
<dt><b>seed device &lt;&gt;</b></dt> 
<dd>A readonly device can be used as a filesystem seed or template (e.g. a CD-ROM containing an OS image). Read/write devices can be added to store modifications (using <i>copy on write</i>), changes to the writable devices are persistent across reboots. The original device remains unchanged and can be removed at any time (after Btrfs has been instructed to copy over all missing blocks). Multiple read/write file systems can be built from the same seed.</dd> 
<dt><b>single</b></dt> 
<dd>A block group profile storing a single copy of each piece of data.</dd> 
<dt><b>snapshot &lt;&gt;</b></dt> 
<dd>A <i>subvolume</i> which is a <i>copy on write</i> copy of another subvolume. The two subvolumes share all of their common (unmodified) data, which means that snapshots can be used to keep the historical state of a filesystem very cheaply. After the snapshot is made, the original subvolume and the snapshot are of equal status: the original does not &quot;own&quot; the snapshot, and either one can be deleted without affecting the other one.</dd> 
<dt><b>subvolume &lt;&gt;</b></dt> 
<dd>A tree of files and directories inside a btrfs that can be mounted as if it were an independent filesystem. A subvolume is created by taking a reference on the root of another subvolume. Each btrfs filesystem has at least one subvolume, the <i>top-level subvolume</i>, which contains everything else in the filesystem. Additional subvolumes can be created and deleted with the <i>btrfs&lt;</i> tool. All subvolumes share the same pool of free space in the filesystem. See also <i>default subvolume</i>.</dd> 
<dt><b>super block</b></dt> 
<dd>A special metadata block that is a main access point of the filesystem structures. It's size is fixed and there are fixed locations on the devices used for detecting and opening the filesystem. Updating the superblock defines one <i>transaction</i>. The super blocks contains filesystem identification (UUID), checksum type, block pointers to fundamental trees, features and creation parameters.</dd> 
<dt><b>system array</b></dt> 
<dd>A technical term for <i>super block</i> metadata describing how to assemble a filesystem from multiple device, storing information about chunks and devices that are required to be scanned/registered at the time the mount happens. Scanning is done by command <b>btrfs device scan</b>, alternatively all the required devices can be specified by a mount option <i>device=/path</i>.</dd> 
<dt><b>top-level subvolume</b></dt> 
<dd>The <i>subvolume</i> at the very top of the filesystem. This is the only subvolume present in a newly-created btrfs filesystem, and internally has ID 5, otherwise could be referenced as 0 (e.g. within the <i>set-default</i> subcommand of <i>btrfs</i>).</dd> 
<dt><b>transaction</b></dt> 
<dd>A consistent set of changes. To avoid generating very large amounts of disk activity, btrfs caches changes in RAM for up to 30 seconds (sometimes more often if the filesystem is running short on space or doing a lot of <i>fsync*s), and then writes (commits) these changes out</i> <i>to disk in one go (using *copy on write</i> behaviour). This period of caching is called a transaction. Only one transaction is active on the filesystem at any one time.</dd> 
<dt><b>transid</b></dt> 
<dd>An alternative term for <i>generation</i>.</dd> 
<dt><b>writeback</b></dt> 
<dd><i>Writeback</i> in the context of the Linux kernel can be defined as the process of writing &quot;dirty&quot; memory from the page cache to the disk, when certain conditions are met (timeout, number of dirty pages over a ratio).</dd>
</dl><h2>STORAGE MODEL, HARDWARE CONSIDERATIONS</h2> <h3>Storage model</h3>
<p><i>A storage model is a model that captures key physical aspects of data</i> <i>structure in a data store. A filesystem is the logical structure organizing</i> <i>data on top of the storage device.</i></p>
<p>The filesystem assumes several features or limitations of the storage device and utilizes them or applies measures to guarantee reliability. BTRFS in particular is based on a COW (copy on write) mode of writing, i.e. not updating data in place but rather writing a new copy to a different location and then atomically switching the pointers.</p>
<p>In an ideal world, the device does what it promises. The filesystem assumes that this may not be true so additional mechanisms are applied to either detect misbehaving hardware or get valid data by other means. The devices may (and do) apply their own detection and repair mechanisms but we won't assume any.</p>
<p>The following assumptions about storage devices are considered (sorted by importance, numbers are for further reference):</p> <dl> 
<dt>1.</dt> 
<dd>atomicity of reads and writes of blocks/sectors (the smallest unit of data the device presents to the upper layers)</dd> 
<dt>2.</dt> 
<dd>there's a flush command that instructs the device to forcibly order writes before and after the command; alternatively there's a barrier command that facilitates the ordering but may not flush the data</dd> 
<dt>3.</dt> 
<dd>data sent to write to a given device offset will be written without further changes to the data and to the offset</dd> 
<dt>4.</dt> 
<dd>writes can be reordered by the device, unless explicitly serialized by the flush command</dd> 
<dt>5.</dt> 
<dd>reads and writes can be freely reordered and interleaved</dd>
</dl><p>The consistency model of BTRFS builds on these assumptions. The logical data updates are grouped, into a generation, written on the device, serialized by the flush command and then the super block is written ending the generation. All logical links among metadata comprising a consistent view of the data may not cross the generation boundary.</p> <h3>When things go wrong</h3>
<p><b>No or partial atomicity of block reads/writes (1)</b></p> <ul> <li><i>Problem</i>: a partial block contents is written (<i>torn write</i>), e.g. due to a power glitch or other electronics failure during the read/write</li> <li><i>Detection</i>: checksum mismatch on read</li> <li><i>Repair</i>: use another copy or rebuild from multiple blocks using some encoding scheme</li>
</ul><p><b>The flush command does not flush (2)</b></p>
<p>This is perhaps the most serious problem and impossible to mitigate by filesystem without limitations and design restrictions. What could happen in the worst case is that writes from one generation bleed to another one, while still letting the filesystem consider the generations isolated. Crash at any point would leave data on the device in an inconsistent state without any hint what exactly got written, what is missing and leading to stale metadata link information.</p>
<p>Devices usually honor the flush command, but for performance reasons may do internal caching, where the flushed data are not yet persistently stored. A power failure could lead to a similar scenario as above, although it's less likely that later writes would be written before the cached ones. This is beyond what a filesystem can take into account. Devices or controllers are usually equipped with batteries or capacitors to write the cache contents even after power is cut. (<i>Battery backed write cache</i>)</p>
<p><b>Data get silently changed on write (3)</b></p>
<p>Such thing should not happen frequently, but still can happen spuriously due the complex internal workings of devices or physical effects of the storage media itself.</p> <ul> <li><i>Problem</i>: while the data are written atomically, the contents get changed</li> <li><i>Detection</i>: checksum mismatch on read</li> <li><i>Repair</i>: use another copy or rebuild from multiple blocks using some encoding scheme</li>
</ul><p><b>Data get silently written to another offset (3)</b></p>
<p>This would be another serious problem as the filesystem has no information when it happens. For that reason the measures have to be done ahead of time. This problem is also commonly called <i>ghost write</i>.</p>
<p>The metadata blocks have the checksum embedded in the blocks, so a correct atomic write would not corrupt the checksum. It's likely that after reading such block the data inside would not be consistent with the rest. To rule that out there's embedded block number in the metadata block. It's the logical block number because this is what the logical structure expects and verifies.</p>
<p>The following is based on information publicly available, user feedback, community discussions or bug report analyses. It's not complete and further research is encouraged when in doubt.</p> <h3>Main memory</h3>
<p>The data structures and raw data blocks are temporarily stored in computer memory before they get written to the device. It is critical that memory is reliable because even simple bit flips can have vast consequences and lead to damaged structures, not only in the filesystem but in the whole operating system.</p>
<p>Based on experience in the community, memory bit flips are more common than one would think. When it happens, it's reported by the tree-checker or by a checksum mismatch after reading blocks. There are some very obvious instances of bit flips that happen, e.g. in an ordered sequence of keys in metadata blocks. We can easily infer from the other data what values get damaged and how. However, fixing that is not straightforward and would require cross-referencing data from the entire filesystem to see the scope.</p>
<p>If available, ECC memory should lower the chances of bit flips, but this type of memory is not available in all cases. A memory test should be performed in case there's a visible bit flip pattern, though this may not detect a faulty memory module because the actual load of the system could be the factor making the problems appear. In recent years attacks on how the memory modules operate have been demonstrated (<i>rowhammer</i>) achieving specific bits to be flipped. While these were targeted, this shows that a series of reads or writes can affect unrelated parts of memory.</p>
<p>Block group profiles with redundancy (like RAID1) will not protect against memory errors as the blocks are first stored in memory before they are written to the devices from the same source.</p>
<p>A filesystem mounted read-only will not affect the underlying block device in almost 100% (with highly unlikely exceptions). The exception is a tree-log that needs to be replayed during mount (and before the read-only mount takes place), working memory is needed for that and that can be affected by bit flips. There's a theoretical case where bit flip changes the filesystem status from read-only to read-write.</p>
<p>Further reading:</p> <ul> <li>&lt;https://en.wikipedia.org/wiki/Row_hammer&gt;</li> <li>memory overclocking, XMP, potential risks</li>
</ul><p>What to do:</p> <ul> <li>run <i>memtest</i>, note that sometimes memory errors happen only when the system is under heavy load that the default memtest cannot trigger</li> <li>memory errors may appear as filesystem going read-only due to &quot;pre write&quot; check, that verify meta data before they get written but fail some basic consistency checks</li> <li>newly built systems should be tested before being put to production use, ideally start a IO/CPU load that will be run on such system later; namely systems that will utilize overclocking or special performance features</li>
</ul><h3>Direct memory access (DMA)</h3>
<p>Another class of errors is related to DMA (direct memory access) performed by device drivers. While this could be considered a software error, the data transfers that happen without CPU assistance may accidentally corrupt other pages. Storage devices utilize DMA for performance reasons, the filesystem structures and data pages are passed back and forth, making errors possible in case page life time is not properly tracked.</p>
<p>There are lots of quirks (device-specific workarounds) in Linux kernel drivers (regarding not only DMA) that are added when found. The quirks may avoid specific errors or disable some features to avoid worse problems.</p>
<p>What to do:</p> <ul> <li>use up-to-date kernel (recent releases or maintained long term support versions)</li> <li>as this may be caused by faulty drivers, keep the systems up-to-date</li>
</ul><h3>Rotational disks (HDD)</h3>
<p>Rotational HDDs typically fail at the level of individual sectors or small clusters. Read failures are caught on the levels below the filesystem and are returned to the user as <i>EIO - Input/output error</i>. Reading the blocks repeatedly may return the data eventually, but this is better done by specialized tools and filesystem takes the result of the lower layers. Rewriting the sectors may trigger internal remapping but this inevitably leads to data loss.</p>
<p>Disk firmware is technically software but from the filesystem perspective is part of the hardware. IO requests are processed, and caching or various other optimizations are performed, which may lead to bugs under high load or unexpected physical conditions or unsupported use cases.</p>
<p>Disks are connected by cables with two ends, both of which can cause problems when not attached properly. Data transfers are protected by checksums and the lower layers try hard to transfer the data correctly or not at all. The errors from badly-connecting cables may manifest as large amount of failed read or write requests, or as short error bursts depending on physical conditions.</p>
<p>What to do:</p> <dl> 
<dt>•</dt> 
<dd>check <b>smartctl</b> for potential issues</dd>
</dl><h3>Solid state drives (SSD)</h3>
<p>The mechanism of information storage is different from HDDs and this affects the failure mode as well. The data are stored in cells grouped in large blocks with limited number of resets and other write constraints. The firmware tries to avoid unnecessary resets and performs optimizations to maximize the storage media lifetime. The known techniques are deduplication (blocks with same fingerprint/hash are mapped to same physical block), compression or internal remapping and garbage collection of used memory cells. Due to the additional processing there are measures to verify the data e.g. by ECC codes.</p>
<p>The observations of failing SSDs show that the whole electronic fails at once or affects a lot of data (e.g. stored on one chip). Recovering such data may need specialized equipment and reading data repeatedly does not help as it's possible with HDDs.</p>
<p>There are several technologies of the memory cells with different characteristics and price. The lifetime is directly affected by the type and frequency of data written. Writing &quot;too much&quot; distinct data (e.g. encrypted) may render the internal deduplication ineffective and lead to a lot of rewrites and increased wear of the memory cells.</p>
<p>There are several technologies and manufacturers so it's hard to describe them but there are some that exhibit similar behaviour:</p> <ul> <li>expensive SSD will use more durable memory cells and is optimized for reliability and high load</li> <li>cheap SSD is projected for a lower load (&quot;desktop user&quot;) and is optimized for cost, it may employ the optimizations and/or extended error reporting partially or not at all</li>
</ul><p>It's not possible to reliably determine the expected lifetime of an SSD due to lack of information about how it works or due to lack of reliable stats provided by the device.</p>
<p>Metadata writes tend to be the biggest component of lifetime writes to a SSD, so there is some value in reducing them. Depending on the device class (high end/low end) the features like DUP block group profiles may affect the reliability in both ways:</p> <ul> <li><i>high end</i> are typically more reliable and using <i>single</i> for data and metadata could be suitable to reduce device wear</li> <li><i>low end</i> could lack ability to identify errors so an additional redundancy at the filesystem level (checksums, <i>DUP</i>) could help</li>
</ul><p>Only users who consume 50 to 100% of the SSD's actual lifetime writes need to be concerned by the write amplification of btrfs DUP metadata. Most users will be far below 50% of the actual lifetime, or will write the drive to death and discover how many writes 100% of the actual lifetime was. SSD firmware often adds its own write multipliers that can be arbitrary and unpredictable and dependent on application behavior, and these will typically have far greater effect on SSD lifespan than DUP metadata. It's more or less impossible to predict when a SSD will run out of lifetime writes to within a factor of two, so it's hard to justify wear reduction as a benefit.</p>
<p>Further reading:</p> <ul> <li>&lt;https://www.snia.org/educational-library/ssd-and-deduplication-end-spinning-disk-2012&gt;</li> <li>&lt;https://www.snia.org/educational-library/realities-solid-state-storage-2013-2013&gt;</li> <li>&lt;https://www.snia.org/educational-library/ssd-performance-primer-2013&gt;</li> <li>&lt;https://www.snia.org/educational-library/how-controllers-maximize-ssd-life-2013&gt;</li>
</ul><p>What to do:</p> <ul> <li>run <b>smartctl</b> or self-tests to look for potential issues</li> <li>keep the firmware up-to-date</li>
</ul><h3>NVM express, non-volatile memory (NVMe)</h3>
<p>NVMe is a type of persistent memory usually connected over a system bus (PCIe) or similar interface and the speeds are an order of magnitude faster than SSD. It is also a non-rotating type of storage, and is not typically connected by a cable. It's not a SCSI type device either but rather a complete specification for logical device interface.</p>
<p>In a way the errors could be compared to a combination of SSD class and regular memory. Errors may exhibit as random bit flips or IO failures. There are tools to access the internal log (<b>nvme log</b> and <b>nvme-cli</b>) for a more detailed analysis.</p>
<p>There are separate error detection and correction steps performed e.g. on the bus level and in most cases never making in to the filesystem level. Once this happens it could mean there's some systematic error like overheating or bad physical connection of the device. You may want to run self-tests (using <b>smartctl</b>).</p> <ul> <li>&lt;https://en.wikipedia.org/wiki/NVM_Express&gt;</li> <li>&lt;https://www.smartmontools.org/wiki/NVMe_Support&gt;</li>
</ul><h3>Drive firmware</h3>
<p>Firmware is technically still software but embedded into the hardware. As all software has bugs, so does firmware. Storage devices can update the firmware and fix known bugs. In some cases the it's possible to avoid certain bugs by quirks (device-specific workarounds) in Linux kernel.</p>
<p>A faulty firmware can cause wide range of corruptions from small and localized to large affecting lots of data. Self-repair capabilities may not be sufficient.</p>
<p>What to do:</p> <ul> <li>check for firmware updates in case there are known problems, note that updating firmware can be risky on itself</li> <li>use up-to-date kernel (recent releases or maintained long term support versions)</li>
</ul><h3>SD flash cards</h3>
<p>There are a lot of devices with low power consumption and thus using storage media based on low power consumption too, typically flash memory stored on a chip enclosed in a detachable card package. An improperly inserted card may be damaged by electrical spikes when the device is turned on or off. The chips storing data in turn may be damaged permanently. All types of flash memory have a limited number of rewrites, so the data are internally translated by FTL (flash translation layer). This is implemented in firmware (technically a software) and prone to bugs that manifest as hardware errors.</p>
<p>Adding redundancy like using DUP profiles for both data and metadata can help in some cases but a full backup might be the best option once problems appear and replacing the card could be required as well.</p> <h3>Hardware as the main source of filesystem corruptions</h3>
<p><b>If you use unreliable hardware and don't know about that, don't blame the</b> <b>filesystem when it tells you.</b></p> <h2>SEE ALSO</h2>
<p>acl(5) &lt;https://man7.org/linux/man-pages/man5/acl.5.html&gt;, <a href="/docs/linux/man/8-btrfs/">btrfs</a>(8) &lt;&gt;, <a href="/docs/linux/man/1-chattr/">chattr</a>(1) &lt;https://man7.org/linux/man-pages/man1/chattr.1.html&gt;, <a href="/docs/linux/man/8-fstrim/">fstrim</a>(8) &lt;https://man7.org/linux/man-pages/man8/fstrim.8.html&gt;, <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) &lt;https://man7.org/linux/man-pages/man2/ioctl.2.html&gt;, btrfs-ioctl(2) &lt;&gt;, <a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-mount/">mount</a>(8) &lt;https://man7.org/linux/man-pages/man8/mount.8.html&gt;, <a href="/docs/linux/man/8-swapon/">swapon</a>(8) &lt;https://man7.org/linux/man-pages/man8/swapon.8.html&gt;</p>
