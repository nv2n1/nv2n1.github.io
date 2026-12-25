---
title: "btrfs-filesystem(8)"
name: "btrfs-filesystem"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-filesystem/"
description: "btrfs-filesystem – command group that primarily does work on the whole filesystems"
---

<p>btrfs-filesystem – command group that primarily does work on the whole filesystems</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs filesystem &lt;subcommand&gt; &lt;args&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>btrfs filesystem</b> is used to perform several whole filesystem level tasks, including all the regular filesystem operations like resizing, space stats, label setting/getting, and defragmentation. There are other whole filesystem tasks like scrub or balance that are grouped in separate commands (<a href="/docs/linux/man/8-btrfs-scrub/">btrfs-scrub</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-balance/">btrfs-balance</a>(8) &lt;&gt;).</p> <h2>SUBCOMMAND</h2> <dl> 
<dt><b>df [options] &lt;path&gt;</b></dt> 
<dd>Show a terse summary information about allocation of block group types of a given mount point. The original purpose of this command was a debugging helper. The output needs to be further interpreted and is not suitable for quick overview. <p>An example with description:</p> </dd>
</dl> <ul> <li>device size: <i>1.9TiB</i>, one device, no RAID</li> <li>filesystem size: <i>1.9TiB</i></li> <li>created with: <b>mkfs.btrfs -d single -m single</b></li>
</ul>
 
<pre>$ btrfs filesystem df /path
Data, single: total=1.15TiB, used=1.13TiB
System, single: total=32.00MiB, used=144.00KiB
Metadata, single: total=12.00GiB, used=6.45GiB
GlobalReserve, single: total=512.00MiB, used=0.00B
</pre>

<ul> <li><i>Data</i>, <i>System</i> and <i>Metadata</i> are separate block group types. <i>GlobalReserve</i> is an artificial and internal emergency space, see below.</li> <li><i>single</i> -- the allocation profile, defined at mkfs time</li> <li><i>total</i> -- sum of space reserved for all allocation profiles of the given type, i.e. all Data/single. Note that it's not total size of filesystem.</li> <li><i>used</i> -- sum of used space of the above, i.e. file extents, metadata blocks</li>
</ul>
<p><i>GlobalReserve</i> is an artificial and internal emergency space. It is used e.g. when the filesystem is full. Its <i>total</i> size is dynamic based on the filesystem size, usually not larger than 512MiB, <i>used</i> may fluctuate.</p>
<p>The GlobalReserve is a portion of Metadata. In case the filesystem metadata is exhausted, <i>GlobalReserve/total + Metadata/used = Metadata/total</i>. Otherwise there appears to be some unused space of Metadata.</p>
<p><b>Options</b></p> <dl> 
<dt><b>-b|--raw</b></dt> 
<dd>raw numbers in bytes, without the <i>B</i> suffix</dd> 
<dt><b>-h|--human-readable</b></dt> 
<dd>print human friendly numbers, base 1024, this is the default</dd>
</dl>

<dl> 
<dt><b>-H</b></dt> 
<dd>print human friendly numbers, base 1000</dd> 
<dt><b>--iec</b></dt> 
<dd>select the 1024 base for the following options, according to the IEC standard</dd> 
<dt><b>--si</b></dt> 
<dd>select the 1000 base for the following options, according to the SI standard</dd>
</dl>

<dl> 
<dt><b>-k|--kbytes</b></dt> 
<dd>show sizes in KiB, or kB with --si</dd> 
<dt><b>-m|--mbytes</b></dt> 
<dd>show sizes in MiB, or MB with --si</dd> 
<dt><b>-g|--gbytes</b></dt> 
<dd>show sizes in GiB, or GB with --si</dd> 
<dt><b>-t|--tbytes</b></dt> 
<dd>show sizes in TiB, or TB with --si</dd>
</dl>
<p>If conflicting options are passed, the last one takes precedence.</p><dl> 
<dt><b>defragment [options] &lt;file&gt;|&lt;dir&gt; [&lt;file&gt;|&lt;dir&gt;...]</b></dt> 
<dd>Defragment file data on a mounted filesystem. Requires kernel 2.6.33 and newer. <p>If <i>-r</i> is passed, files in <i>dir</i> will be defragmented recursively (not descending to subvolumes, mount points and directory symlinks). The start position and the number of bytes to defragment can be specified by start and length using <i>-s</i> and <i>-l</i> options below. Extents bigger than value given by <i>-t</i> will be skipped, otherwise this value is used as a target extent size, but is only advisory and may not be reached if the free space is too fragmented. Use 0 to take the kernel default, which is 256KiB but may change in the future. You can also turn on compression in defragment operations.</p> <p><b>Warning:</b></p> </dd>
</dl> <p>Defragmenting with Linux kernel versions &lt; 3.9 or ≥ 3.14-rc2 as well as with Linux stable kernel versions ≥ 3.10.31, ≥ 3.12.12 or ≥ 3.13.4 will break up the reflinks of COW data (for example files copied with <b>cp --reflink</b>, snapshots or de-duplicated data). This may cause considerable increase of space usage depending on the broken up reflinks.</p><p><b>Note:</b></p> <p>Directory arguments without <i>-r</i> do not defragment files recursively but will defragment certain internal trees (extent tree and the subvolume tree). This has been confusing and could be removed in the future.</p><p>For <i>start</i>, <i>len</i>, <i>size</i> it is possible to append units designator: <i>K</i>, <i>M</i>, <i>G</i>, <i>T</i>, <i>P</i>, or <i>E</i>, which represent KiB, MiB, GiB, TiB, PiB, or EiB, respectively (case does not matter).</p>
<p><b>Options</b></p> <dl> 
<dt><b>-c[&lt;algo&gt;]</b></dt> 
<dd>compress file contents while defragmenting. Optional argument selects the compression algorithm, <i>zlib</i> (default), <i>lzo</i> or <i>zstd</i>. Currently it's not possible to select no compression. See also section <i>EXAMPLES</i>.</dd> 
<dt><b>-L|--level &lt;level&gt;</b></dt> 
<dd>Since kernel 6.15 the compression can also take the level parameter which will be used only for the defragmentation and overrides the eventual mount option compression level. Valid levels depend on the compression algorithms: <i>zlib</i> 1..9, <i>lzo</i> does not have any levels, <i>zstd</i> the standard levels 1..15 and also the realtime -1..-15.</dd>
</dl>

<dl> 
<dt><b>--nocomp</b></dt> 
<dd>Do not compress while defragmenting, uncompress extents if needed.</dd> 
<dt><b>-r</b></dt> 
<dd>defragment files recursively in given directories, does not descend to subvolumes or mount points</dd> 
<dt><b>-f</b></dt> 
<dd>flush data for each file before going to the next file. <p>This will limit the amount of dirty data to current file, otherwise the amount accumulates from several files and will increase system load. This can also lead to ENOSPC if there's too much dirty data to write and it's not possible to make the reservations for the new data (i.e. how the COW design works).</p> </dd>
</dl>

<dl> 
<dt><b>-s &lt;start&gt;[kKmMgGtTpPeE]</b></dt> 
<dd>defragmentation will start from the given offset, default is beginning of a file</dd> 
<dt><b>-l &lt;len&gt;[kKmMgGtTpPeE]</b></dt> 
<dd>defragment only up to <i>len</i> bytes, default is the file size</dd> 
<dt><b>-t &lt;size&gt;[kKmMgGtTpPeE]</b></dt> 
<dd>target extent size, do not touch extents bigger than <i>size</i>, default: 32MiB <p>The value is only advisory and the final size of the extents may differ, depending on the state of the free space and fragmentation or other internal logic. Reasonable values are from tens to hundreds of megabytes.</p> </dd>
</dl>

<dl> 
<dt><b>--step</b><i> SIZE</i></dt> 
<dd>Perform defragmentation in the range in SIZE steps and flush (<i>-f</i>) after each one. The range is default (the whole file) or given by <i>-s</i> and <i>-l</i>, split into the steps or done in one go if the step is larger. Minimum range size is 256KiB. With verbosity options the progress of defragmentation will be also printed.</dd> 
<dt><b>-v</b></dt> 
<dd>(deprecated) alias for global <i>-v</i> option</dd>
</dl>
<dl> 
<dt><b>du [options] &lt;path&gt; [&lt;path&gt;..]</b></dt> 
<dd>Calculate disk usage of the target files using FIEMAP. For individual files, it will report a count of total bytes, and exclusive (not shared) bytes. We also calculate a 'set shared' value which is described below. <p>Each argument to <b>btrfs filesystem du</b> will have a <i>set shared</i> value calculated for it. We define each <i>set</i> as those files found by a recursive search of an argument (recursion descends to subvolumes but not mount points). The <i>set shared</i> value then is a sum of all shared space referenced by the set.</p> <p><i>set shared</i> takes into account overlapping shared extents, hence it isn't as simple as adding up shared extents.</p> <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-s|--summarize</b></dt> 
<dd>display only a total for each argument</dd>
</dl>

<dl> 
<dt><b>--raw</b></dt> 
<dd>raw numbers in bytes, without the <i>B</i> suffix.</dd> 
<dt><b>--human-readable</b></dt> 
<dd>print human friendly numbers, base 1024, this is the default</dd> 
<dt><b>--iec</b></dt> 
<dd>select the 1024 base for the following options, according to the IEC standard.</dd> 
<dt><b>--si</b></dt> 
<dd>select the 1000 base for the following options, according to the SI standard.</dd> 
<dt><b>--kbytes</b></dt> 
<dd>show sizes in KiB, or kB with --si.</dd> 
<dt><b>--mbytes</b></dt> 
<dd>show sizes in MiB, or MB with --si.</dd> 
<dt><b>--gbytes</b></dt> 
<dd>show sizes in GiB, or GB with --si.</dd> 
<dt><b>--tbytes</b></dt> 
<dd>show sizes in TiB, or TB with --si.</dd>
</dl>
<dl> 
<dt><b>label [&lt;device&gt;|&lt;mountpoint&gt;] [&lt;newlabel&gt;]</b></dt> 
<dd>Show or update the label of a filesystem. This works on a mounted filesystem or a filesystem image. <p>The <i>newlabel</i> argument is optional. Current label is printed if the argument is omitted.</p> <p><b>Note:</b></p> </dd>
</dl> <p>The maximum allowable length shall be less than 256 chars and must not contain a newline. The trailing newline is stripped automatically.</p><dl> 
<dt><b>mkswapfile [-s size] [-p pagesize] file</b></dt> 
<dd>Create a new file that's suitable and formatted as a swapfile. Default size is 2GiB (minimum size is 40KiB), default page size is from running kernel. <p>A swapfile must be created in a specific way: NOCOW and preallocated. Subvolume containing a swapfile cannot be snapshotted and blocks of an activated swapfile cannot be balanced.</p> <p>Swapfile creation can be achieved by standalone commands too. Activation needs to be done by command <a href="/docs/linux/man/8-swapon/">swapon</a>(8) &lt;https://man7.org/linux/man-pages/man8/swapon.8.html&gt;. See also command <b>btrfs inspect-internal map-swapfile</b> and the Swapfile feature &lt;&gt; description.</p> <p><b>Note:</b></p> </dd>
</dl> <p>The command is a simplified version of 'mkswap', if you want to set label or other parameters please use 'mkswap' proper.</p><p><b>Options</b></p> <dl> 
<dt><b>-p|--pagesize SIZE</b></dt> 
<dd>specify page size (k/m/g/e/p suffix), default is from running kernel, must be power of two, in the range 4K..64K</dd> 
<dt><b>-s|--size SIZE</b></dt> 
<dd>Create swapfile of a given size SIZE (accepting k/m/g/e/p suffix).</dd> 
<dt><b>-U|--uuid UUID</b></dt> 
<dd>specify UUID to use, or a special value: clear (all zeros), random, time (time-based random)</dd>
</dl>
<dl> 
<dt><b>resize [options] [&lt;devid&gt;:][+/-]&lt;size&gt;[kKmMgGtTpPeE]|[&lt;devid&gt;:]max &lt;path&gt;</b></dt> 
<dd>Resize a mounted filesystem identified by <i>path</i>. A particular device can be resized by specifying a <i>devid</i>. <p><b>Note:</b></p> </dd>
</dl> <p>To resize a file containing a BTRFS image, please use the --offline flag.</p><p>The <i>devid</i> can be found in the output of <b>btrfs filesystem show</b> and defaults to 1 if not specified. The <i>size</i> parameter specifies the new size of the filesystem. If the prefix <i>+</i> or <i>-</i> is present the size is increased or decreased by the quantity <i>size</i>. If no units are specified, bytes are assumed for <i>size</i>. Optionally, the size parameter may be suffixed by one of the following unit designators: <i>K</i>, <i>M</i>, <i>G</i>, <i>T</i>, <i>P</i>, or <i>E</i>, which represent KiB, MiB, GiB, TiB, PiB, or EiB, respectively (case does not matter).</p>
<p>If <i>max</i> is passed, the filesystem will occupy all available space on the device respecting <i>devid</i> (remember, devid 1 by default).</p>
<p>The resize command does not manipulate the size of underlying partition. If you wish to enlarge/reduce a filesystem, you must make sure you expand the partition before enlarging the filesystem and shrink the partition after reducing the size of the filesystem. This can be done using <a href="/docs/linux/man/8-fdisk/">fdisk</a>(8) &lt;https://man7.org/linux/man-pages/man8/fdisk.8.html&gt; or <a href="/docs/linux/man/8-parted/">parted</a>(8) &lt;https://man7.org/linux/man-pages/man8/parted.8.html&gt; to delete the existing partition and recreate it with the new desired size. When recreating the partition make sure to use the same starting partition offset as before.</p>
<p>The size of the portion that the filesystem uses of an underlying device can be determined via the <b>btrfs filesystem show --raw</b> command on the filesystem’s mount point (where it’s given for each <i>devid</i> after the string <i>size</i> or via the <b>btrfs inspect-internal dump-super</b> command on the specific device (where it’s given as the value of <i>dev_item.total_bytes</i>, which is not to be confused with <i>total_bytes</i>). The value is also the address of the first byte not used by the filesystem.</p>
<p>Growing is usually instant as it only updates the size. However, shrinking could take a long time if there are data in the device area that's beyond the new end. Relocation of the data takes time.</p>
<p>Note that there's a lower limit on the new size (either specified as an absolute size or difference) that is checked by kernel and rejected eventually as invalid. Lower values will print a warning but still pass the request to kernel. The currently known value is 256MiB.</p>
<p>See also section <i>EXAMPLES</i>.</p>
<p><b>Options</b></p> <dl> 
<dt><b>--enqueue</b></dt> 
<dd>wait if there's another exclusive operation running, otherwise continue</dd> 
<dt><b>--offline</b></dt> 
<dd>resize an unmounted (offline) filesystem <p><b>Warning:</b></p> </dd>
</dl> <p>The offline resize functionality currently supports <b>only increasing</b> the size of <b>single-device</b> filesystems. IOW, shrinking and multi-device filesystems are <b>not supported</b> with this option.</p><p>For filesystems stored in regular files, the file will be truncated to the new size as part of the resize operation. This flag is cannot be used together with with --enqueue since offline resizing is synchronous.</p>
<dl> 
<dt><b>show [options] [&lt;path&gt;|&lt;uuid&gt;|&lt;device&gt;|&lt;label&gt;]</b></dt> 
<dd>Show the btrfs filesystem with some additional info about devices and space allocation. <p>If no option none of <i>path</i>/<i>uuid</i>/<i>device</i>/<i>label</i> is passed, information about all the BTRFS filesystems is shown, both mounted and unmounted.</p> <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-m|--mounted</b></dt> 
<dd>probe kernel for mounted BTRFS filesystems</dd> 
<dt><b>-d|--all-devices</b></dt> 
<dd>scan all devices under <b>/dev</b>, otherwise the devices list is extracted from the <b>/proc/partitions</b> file. This is a fallback option if there's no device node manager (like udev) available in the system.</dd>
</dl>

<dl> 
<dt><b>--raw</b></dt> 
<dd>raw numbers in bytes, without the <i>B</i> suffix</dd> 
<dt><b>--human-readable</b></dt> 
<dd>print human friendly numbers, base 1024, this is the default</dd> 
<dt><b>--iec</b></dt> 
<dd>select the 1024 base for the following options, according to the IEC standard</dd> 
<dt><b>--si</b></dt> 
<dd>select the 1000 base for the following options, according to the SI standard</dd> 
<dt><b>--kbytes</b></dt> 
<dd>show sizes in KiB, or kB with --si</dd> 
<dt><b>--mbytes</b></dt> 
<dd>show sizes in MiB, or MB with --si</dd> 
<dt><b>--gbytes</b></dt> 
<dd>show sizes in GiB, or GB with --si</dd> 
<dt><b>--tbytes</b></dt> 
<dd>show sizes in TiB, or TB with --si</dd>
</dl>
<dl> 
<dt><b>commit-stats</b></dt> 
<dd>Print number of commits and time stats since mount. This is also available in <b>/sys/fs/btrfs/FSID/commit_stats</b>. The stats are not persistent and are collected since mount of the filesystem, one of them can be reset to zero (<i>Max commit duration</i>).</dd>
</dl> 
<pre>UUID: bd18ebe1-7e1d-414f-a3d5-2644388b51cc
Commit stats since mount:
  Total commits:                  1133
  Last commit duration:              0ms
  Max commit duration:              10ms
  Total time spent in commit:     4543ms
</pre>
<p><b>Options</b></p> <dl> 
<dt><b>-z|--reset</b></dt> 
<dd>print stats and reset 'max_commit_ms' (needs root)</dd>
</dl>
<dl> 
<dt><b>sync &lt;path&gt;</b></dt> 
<dd>Force a sync of the filesystem at <i>path</i>, similar to the <a href="/docs/linux/man/1-sync/">sync</a>(1) &lt;https://man7.org/linux/man-pages/man1/sync.1.html&gt; command. In addition, it starts cleaning of deleted subvolumes. To wait for the subvolume deletion to complete use the <b>btrfs subvolume sync</b> command.</dd> 
<dt><b>usage [options] &lt;path&gt; [&lt;path&gt;...]</b></dt> 
<dd>Show detailed information about internal filesystem usage. This is supposed to replace the <b>btrfs filesystem df</b> command in the long run. <p>The level of detail can differ if the command is run under a regular or the root user (due to use of restricted ioctl). For both there's a summary section with information about space usage:</p> </dd>
</dl> 
<pre>$ btrfs filesystem usage /path
WARNING: cannot read detailed chunk info, RAID5/6 numbers will be incorrect, run as root
Overall:
    Device size:                   1.82TiB
    Device allocated:              1.17TiB
    Device unallocated:          669.99GiB
    Device missing:                  0.00B
    Device slack:                  1.00GiB
    Used:                          1.14TiB
    Free (estimated):            692.57GiB      (min: 692.57GiB)
    Free (statfs, df)            692.57GiB
    Data ratio:                       1.00
    Metadata ratio:                   1.00
    Global reserve:              512.00MiB      (used: 0.00B)
    Multiple profiles:                  no
</pre>

<ul> <li><i>Device size</i> -- sum of raw device capacity available to the filesystem, note that this may not be the same as the total device size (the difference is accounted as slack)</li> <li><i>Device allocated</i> -- sum of total space allocated for data/metadata/system profiles, this also accounts space reserved but not yet used for extents</li> <li><i>Device unallocated</i> -- the remaining unallocated space for future allocations (difference of the above two numbers)</li> <li><i>Device missing</i> -- sum of capacity of all missing devices</li> <li><i>Device slack</i> -- sum of slack space on all devices (difference between entire device size and the space occupied by filesystem)</li> <li><i>Used</i> -- sum of the used space of data/metadata/system profiles, not including the reserved space</li> <li><i>Free (estimated)</i> -- approximate size of the remaining free space usable for data, including currently allocated space and estimating the usage of the unallocated space based on the block group profiles, the <i>min</i> is the lower bound of the estimate in case multiple profiles are present</li> <li><i>Free (statfs, df)</i> -- the amount of space available for data as reported by the <b>statfs/statvfs</b> syscall, also returned as <i>Avail</i> in the output of <b>df</b>. The value is calculated in a different way and may not match the estimate in some cases (e.g. multiple profiles).</li> <li><i>Data ratio</i> -- ratio of total space for data including redundancy or parity to the effectively usable data space, e.g. single is 1.0, RAID1 is 2.0 and for RAID5/6 it depends on the number of devices</li> <li><i>Metadata ratio</i> -- ditto, for metadata</li> <li><i>Global reserve</i> -- portion of metadata currently used for global block reserve, used for emergency purposes (like deletion on a full filesystem)</li> <li><i>Multiple profiles</i> -- what block group types (data, metadata) have more than one profile (single, raid1, ...), see <a href="/docs/linux/man/5-btrfs/">btrfs</a>(5) &lt;&gt; section FILESYSTEMS WITH MULTIPLE PROFILES &lt;#man-btrfs5-filesystem-with-multiple-profiles&gt;.</li>
</ul>
<p>And on a zoned filesystem there are two more lines in the <i>Device</i> section:</p> 
<pre>Device zone unusable:          5.13GiB
Device zone size:            256.00MiB
</pre>

<ul> <li><i>Device zone unusable</i> -- sum of of space that's been used in the past but now is not due to COW and not referenced anymore, the chunks have to be reclaimed and zones reset to make it usable again</li> <li><i>Device zone size</i> -- the reported zone size of the host-managed device, same for all devices</li>
</ul>
<p>The root user will also see stats broken down by block group types:</p> 
<pre>Data,single: Size:1.15TiB, Used:1.13TiB (98.26%)
   /dev/sdb        1.15TiB
Metadata,single: Size:12.00GiB, Used:6.45GiB (53.75%)
   /dev/sdb       12.00GiB
System,single: Size:32.00MiB, Used:144.00KiB (0.44%)
   /dev/sdb       32.00MiB
Unallocated:
   /dev/sdb      669.99GiB
</pre>
<p><i>Data</i> is block group type, <i>single</i> is block group profile, <i>Size</i> is total size occupied by this type, <i>Used</i> is the actually used space, the percent is ratio of <i>Used/Size</i>. The <i>Unallocated</i> is remaining space.</p>
<p><b>Options</b></p> <dl> 
<dt><b>-b|--raw</b></dt> 
<dd>raw numbers in bytes, without the <i>B</i> suffix</dd> 
<dt><b>-h|--human-readable</b></dt> 
<dd>print human friendly numbers, base 1024, this is the default</dd>
</dl>

<dl> 
<dt><b>-H</b></dt> 
<dd>print human friendly numbers, base 1000</dd> 
<dt><b>--iec</b></dt> 
<dd>select the 1024 base for the following options, according to the IEC standard</dd> 
<dt><b>--si</b></dt> 
<dd>select the 1000 base for the following options, according to the SI standard</dd>
</dl>

<dl> 
<dt><b>-k|--kbytes</b></dt> 
<dd>show sizes in KiB, or kB with --si</dd> 
<dt><b>-m|--mbytes</b></dt> 
<dd>show sizes in MiB, or MB with --si</dd> 
<dt><b>-g|--gbytes</b></dt> 
<dd>show sizes in GiB, or GB with --si</dd> 
<dt><b>-t|--tbytes</b></dt> 
<dd>show sizes in TiB, or TB with --si</dd>
</dl>

<dl> 
<dt><b>-T</b></dt> 
<dd>show data in tabular format</dd>
</dl>
<p>If conflicting options are passed, the last one takes precedence.</p><h2>EXAMPLES</h2>
<p><b>$ btrfs filesystem defrag -v -r dir/</b></p>
<p>Recursively defragment files under <b>dir/</b>, print files as they are processed. The file names will be printed in batches, similarly the amount of data triggered by defragmentation will be proportional to last N printed files. The system dirty memory throttling will slow down the defragmentation but there can still be a lot of IO load and the system may stall for a moment.</p>
<p><b>$ btrfs filesystem defrag -v -r -f dir/</b></p>
<p>Recursively defragment files under <b>dir/</b>, be verbose and wait until all blocks are flushed before processing next file. You can note slower progress of the output and lower IO load (proportional to currently defragmented file).</p>
<p><b>$ btrfs filesystem defrag -v -r -f -clzo dir/</b></p>
<p>Recursively defragment files under <b>dir/</b>, be verbose, wait until all blocks are flushed and force file compression.</p>
<p><b>$ btrfs filesystem defrag -v -r -t 64M dir/</b></p>
<p>Recursively defragment files under <b>dir/</b>, be verbose and try to merge extents to be about 64MiB. As stated above, the success rate depends on actual free space fragmentation and the final result is not guaranteed to meet the target even if run repeatedly.</p>
<p><b>$ btrfs filesystem resize -1G /path</b></p>
<p><b>$ btrfs filesystem resize 1:-1G /path</b></p>
<p>Shrink size of the filesystem's device id 1 by 1GiB. The first syntax expects a device with id 1 to exist, otherwise fails. The second is equivalent and more explicit. For a single-device filesystem it's typically not necessary to specify the devid though.</p>
<p><b>$ btrfs filesystem resize max /path</b></p>
<p><b>$ btrfs filesystem resize 1:max /path</b></p>
<p>Let's assume that devid 1 exists and the filesystem does not occupy the whole block device, e.g. it has been enlarged and we want to grow the filesystem. By simply using <i>max</i> as size we will achieve that.</p>
<p><b>Note:</b></p> <p>There are two ways to minimize the filesystem on a given device. The <b>btrfs inspect-internal min-dev-size</b> command, or iteratively shrink in steps.</p><h2>EXIT STATUS</h2>
<p><b>btrfs filesystem</b> returns a zero exit status if it succeeds. Non zero is returned in case of failure.</p> <h2>AVAILABILITY</h2>
<p><b>btrfs</b> is part of btrfs-progs. Please refer to the documentation at &lt;https://btrfs.readthedocs.io&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-btrfs-subvolume/">btrfs-subvolume</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;</p>
