---
title: "btrfs-balance(8)"
name: "btrfs-balance"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-balance/"
description: "btrfs-balance – balance block groups on a btrfs filesystem"
---

<p>btrfs-balance – balance block groups on a btrfs filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs balance &lt;subcommand&gt; &lt;args&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The primary purpose of the balance feature is to spread block groups across all devices so they match constraints defined by the respective profiles. See <a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt; section PROFILES &lt;#man-mkfs-profiles&gt; for more details. The scope of the balancing process can be further tuned by use of filters that can select the block groups to process. Balance works only on a mounted filesystem. Extent sharing is preserved and reflinks are not broken. Files are not defragmented nor recompressed, file extents are preserved but the physical location on devices will change.</p>
<p>The balance operation is cancellable by the user. The on-disk state of the filesystem is always consistent so an unexpected interruption (e.g. system crash, reboot) does not corrupt the filesystem. The progress of the balance operation is temporarily stored as an internal state and will be resumed upon mount, unless the mount option <i>skip_balance</i> is specified.</p>
<p><b>Warning:</b></p> <p>Running balance without filters will take a lot of time as it basically move data/metadata from the whole filesystem and needs to update all block pointers.</p><p>The filters can be used to perform following actions:</p> <ul> <li>convert block group profiles (filter <i>convert</i>)</li> <li>make block group usage more compact (filter <i>usage</i>)</li> <li>perform actions only on a given device (filters <i>devid</i>, <i>drange</i>)</li>
</ul><p>The filters can be applied to a combination of block group types (data, metadata, system). Note that changing only the <i>system</i> type needs the force option. Otherwise <i>system</i> gets automatically converted whenever <i>metadata</i> profile is converted.</p>
<p>When metadata redundancy is reduced (e.g. from RAID1 to single) the force option is also required and it is noted in system log.</p>
<p><b>Note:</b></p> <p>The balance operation needs enough work space, i.e. space that is completely unused in the filesystem, otherwise this may lead to ENOSPC reports. See the section <i>ENOSPC</i> for more details.</p><h2>COMPATIBILITY</h2>
<p><b>Note:</b></p> <p>The balance subcommand also exists under the <b>btrfs filesystem</b> namespace. This still works for backward compatibility but is deprecated and should not be used any more.</p><p><b>Note:</b></p> <p>A short syntax <b>btrfs balance &lt;path&gt;</b> works due to backward compatibility but is deprecated and should not be used any more. Use <b>btrfs balance start</b> command instead.</p><h2>PERFORMANCE IMPLICATIONS</h2>
<p>Balancing operations are very IO intensive and can also be quite CPU intensive, impacting other ongoing filesystem operations. Typically large amounts of data are copied from one location to another, with corresponding metadata updates.</p>
<p>Depending upon the block group layout, it can also be seek heavy. Performance on rotational devices is noticeably worse compared to SSDs or fast arrays.</p> <h2>SUBCOMMAND</h2> <dl> 
<dt><b>cancel &lt;path&gt;</b></dt> 
<dd>cancels a running or paused balance, the command will block and wait until the current block group being processed completes <p>Since kernel 5.7 the response time of the cancellation is significantly improved, on older kernels it might take a long time until currently processed chunk is completely finished.</p> </dd> 
<dt><b>pause &lt;path&gt;</b></dt> 
<dd>pause running balance operation, this will store the state of the balance progress and used filters to the filesystem</dd> 
<dt><b>resume &lt;path&gt;</b></dt> 
<dd>resume interrupted balance, the balance status must be stored on the filesystem from previous run, e.g. after it was paused or forcibly interrupted and mounted again with <i>skip_balance</i></dd> 
<dt><b>start [options] &lt;path&gt;</b></dt> 
<dd>start the balance operation according to the specified filters, without any filters the data and metadata from the whole filesystem are moved. The process runs in the foreground. <p><b>Note:</b></p> </dd>
</dl> <p>The balance command without filters will basically move everything in the filesystem to a new physical location on devices (i.e. it does not affect the logical properties of file extents like offsets within files and extent sharing). The run time is potentially very long, depending on the filesystem size. To prevent starting a full balance by accident, the user is warned and has a few seconds to cancel the operation before it starts. The warning and delay can be skipped with <i>--full-balance</i> option.</p><p>Please note that the filters must be written together with the <i>-d</i>, <i>-m</i> and <i>-s</i> options, because they're optional and bare <i>-d</i> and <i>-m</i> also work and mean no filters.</p>
<p><b>Note:</b></p> <p>When the target profile for conversion filter is <i>raid5</i> or <i>raid6</i>, there's a safety timeout of 10 seconds to warn users about the status of the feature</p><p><b>Options</b></p> <dl> 
<dt><b>-d[&lt;filters&gt;]</b></dt> 
<dd>act on data block groups, see section FILTERS for details about <i>filters</i></dd> 
<dt><b>-m[&lt;filters&gt;]</b></dt> 
<dd>act on metadata chunks, see FILTERS for details about <i>filters</i></dd> 
<dt><b>-s[&lt;filters&gt;]</b></dt> 
<dd>act on system chunks (requires <i>-f</i>), see FILTERS for details about <i>filters</i>.</dd>
</dl>

<dl> 
<dt><b>-f</b></dt> 
<dd>force a reduction of metadata integrity, e.g. when going from <i>raid1</i> to <i>single</i>, or skip safety timeout when the target conversion profile is <i>raid5</i> or <i>raid6</i></dd>
</dl>

<dl> 
<dt><b>--background|--bg</b></dt> 
<dd>run the balance operation asynchronously in the background, uses <a href="/docs/linux/man/2-fork/">fork</a>(2) &lt;https://man7.org/linux/man-pages/man2/fork.2.html&gt; to start the process that calls the kernel ioctl</dd>
</dl>

<dl> 
<dt><b>--enqueue</b></dt> 
<dd>wait if there's another exclusive operation running, otherwise continue</dd> 
<dt><b>-v</b></dt> 
<dd>(deprecated) alias for global '-v' option</dd>
</dl>
<dl> 
<dt><b>status [-v] &lt;path&gt;</b></dt> 
<dd>Show status of running or paused balance. <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-v</b></dt> 
<dd>(deprecated) alias for global <i>-v</i> option</dd>
</dl>
<h2>FILTERS</h2>
<p>From kernel 3.3 onwards, BTRFS balance can limit its action to a subset of the whole filesystem, and can be used to change the replication configuration (e.g. convert data from <b>single</b> to <b>RAID1</b>).</p>
<p>Balance can be limited to a block group profile with the following options:</p> <ul> <li><b>-d</b> for data block groups</li> <li><b>-m</b> for metadata block groups (also implicitly applies to <i>-s</i>)</li> <li><b>-s</b> for system block groups</li>
</ul><p>The options have an optional parameter which means that the parameter must start right after the option without a space (this is mandatory getopt syntax), like <b>-dusage=10</b>. Options for all block group types can be specified in one command.</p>
<p>A filter has the following structure: <b>filter[=params][,filter=...]</b></p>
<p>To combine multiple filters use <b>,</b>, without spaces. Example: <b>-dconvert=raid1,soft</b> Note that most filters can only be specified once per block group profile (data/metadata/system block groups).</p>
<p>BTRFS can have different profiles on a single device or the same profile on multiple device.</p>
<p>The main reason why you want to have different profiles for data and metadata is to provide additional protection of the filesystem's metadata when devices fail, since a single sector of unrecoverable metadata will break the filesystem, while a single sector of lost data can be trivially recovered by deleting the broken file.</p>
<p>Before changing profiles, make sure there is enough unallocated space on existing drives to create new metadata block groups (for filesystems over 50GiB, this is <b>1GB * (number_of_devices + 2))</b>.</p>
<p>Default profiles on BTRFS are:</p> <ul> <li>data: <b>single</b></li> <li></li>
</ul> <dl> 
<dt><b>metadata:</b></dt> 

</dl> <ul> <li>single devices: <b>dup</b></li> <li>multiple devices: <b>raid1</b></li>
</ul>
<p>The available filter types are:</p> <h3>Filter types</h3> <dl> 
<dt><b>profiles=&lt;profiles&gt;</b></dt> 
<dd>Balances only block groups with the given profiles. Parameters are a list of profile names separated by <b>|</b> (pipe).</dd> 
<dt><b>usage=&lt;percent&gt;, usage=&lt;range&gt;</b></dt> 
<dd>Balances only block groups with usage under the given percentage. The value of 0 is allowed and will clean up completely unused block groups, this should not require any new work space allocated. You may want to use <i>usage=0</i> in case balance is returning ENOSPC and your filesystem is not too full. <p>The argument may be a single value or a range. The single value <b>N</b> means <i>at</i> <i>most N percent used</i>, equivalent to <b>..N</b> range syntax. Kernels prior to 4.4 accept only the single value format. The minimum range boundary is inclusive, maximum is exclusive.</p> <p>This filter can only be specified once per block group profile.</p> </dd> 
<dt><b>devid=&lt;id&gt;</b></dt> 
<dd>Balances only block groups which have at least one chunk on the given device. To list devices with ids use <b>btrfs filesystem show</b>. <p>This filter can only be specified once per block group profile.</p> </dd> 
<dt><b>drange=&lt;range&gt;</b></dt> 
<dd>Balance only block groups which overlap with the given byte range on any device. Use in conjunction with <b>devid</b> to filter on a specific device. The parameter is a range specified as <b>start..end</b>. <p>This filter can only be specified once per block group profile.</p> </dd> 
<dt><b>vrange=&lt;range&gt;</b></dt> 
<dd>Balance only block groups which overlap with the given byte range in the filesystem's internal virtual address space. This is the address space that most reports from btrfs in the kernel log use. The parameter is a range specified as <b>start..end</b>. <p>This filter can only be specified once per block group profile.</p> </dd> 
<dt><b>convert=&lt;profile&gt;</b></dt> 
<dd>Convert each selected block group to the given profile name identified by parameters. <p>This filter can only be specified once per block group profile.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Starting with kernel 4.5, the <b>data</b> chunks can be converted to/from the <b>DUP</b> profile on a single device.</p><p>Starting with kernel 4.6, all profiles can be converted to/from <b>DUP</b> on multi-device filesystems.</p>
<p><b>Warning:</b></p> <p>Bad or missing device are not detected immediately during runtime and this depends on some later event like failed write or failed transaction commit. If there's a known failing device, or a device deleted by <b>/sys/block/&lt;dev&gt;/device/delete</b> interface, the device will be still accessed and written to.</p><p>In such case, one should not convert to a profile with lower redundancy (e.g. from <i>RAID1</i> to <i>SINGLE</i>), as attempts to create new chunks on the new devices will cause various problems.</p>
<p>The proper action is to use <b>btrfs replace</b> or <b>btrfs device remove</b> to handle the failing/missing device first. Then convert will work with all devices correctly.</p>
<dl> 
<dt><b>limit=&lt;number&gt;, limit=&lt;range&gt;</b></dt> 
<dd>Process only given number of chunks, after all filters are applied. This can be used to specifically target a chunk in connection with other filters (<b>drange</b>, <b>vrange</b>) or just simply limit the amount of work done by a single balance run. <p>The argument may be a single value or a range. The single value <b>N</b> means <i>at</i> <i>most N chunks</i>, equivalent to <b>..N</b> range syntax. Kernels prior to 4.4 accept only the single value format. The range minimum and maximum are inclusive.</p> <p>This filter can only be specified once per block group profile.</p> </dd> 
<dt><b>stripes=&lt;range&gt;</b></dt> 
<dd>Balance only block groups which have the given number of stripes. The parameter is a range specified as <b>start..end</b>. Makes sense for block group profiles that utilize striping, i.e. RAID0/10/5/6. The range minimum and maximum are inclusive. <p>This filter can only be specified once per block group profile.</p> </dd> 
<dt><b>soft</b></dt> 
<dd>Takes no parameters. Only has meaning when converting between profiles, or When doing convert from one profile to another and soft mode is on, chunks that already have the target profile are left untouched. This is useful e.g. when half of the filesystem was converted earlier but got cancelled. <p>The soft mode switch is (like every other filter) per-type. For example, this means that we can convert metadata chunks the &quot;hard&quot; way while converting data chunks selectively with soft switch.</p> <p>This filter can only be specified once per block group profile.</p> </dd>
</dl><p>Profile names, used in <b>profiles</b> and <b>convert</b> are one of:</p> <ul> <li><b>raid0</b></li> <li><b>raid1</b></li> <li><b>raid1c3</b></li> <li><b>raid1c4</b></li> <li><b>raid10</b></li> <li><b>raid5</b></li> <li><b>raid6</b></li> <li><b>dup</b></li> <li><b>single</b></li>
</ul><p>The mixed data/metadata profiles can be converted in the same way, but conversion between mixed and non-mixed is not implemented. For the constraints of the profiles please refer to <a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt; section PROFILES &lt;#man-mkfs-profiles&gt;.</p> <h2>ENOSPC</h2>
<p>The way balance operates, it usually needs to temporarily create a new block group and move the old data there, before the old block group can be removed. For that it needs the work space, otherwise it fails for ENOSPC reasons. This is not the same ENOSPC as if the free space is exhausted. This refers to the space on the level of block groups, which are bigger parts of the filesystem that contain many file extents.</p>
<p>The free work space can be calculated from the output of the <b>btrfs filesystem show</b> command:</p> 
<pre>Label: 'BTRFS'  uuid: 8a9d72cd-ead3-469d-b371-9c7203276265
        Total devices 2 FS bytes used 77.03GiB
        devid    1 size 53.90GiB used 51.90GiB path /dev/sdc2
        devid    2 size 53.90GiB used 51.90GiB path /dev/sde1
</pre>
<p><i>size</i> - <i>used</i> = <i>free work space</i></p>
<p><i>53.90GiB</i> - <i>51.90GiB</i> = <i>2.00GiB</i></p>
<p>An example of a filter that does not require workspace is <i>usage=0</i>. This will scan through all unused block groups of a given type and will reclaim the space. After that it might be possible to run other filters.</p>
<p><b>CONVERSIONS ON MULTIPLE DEVICES</b></p>
<p>Conversion to profiles based on striping (RAID0, RAID5/6) require the work space on each device. An interrupted balance may leave partially filled block groups that consume the work space.</p> <h2>EXAMPLES</h2>
<p>A more comprehensive example when going from one to multiple devices, and back, can be found in section <i>TYPICAL USECASES</i> of <a href="/docs/linux/man/8-btrfs-device/">btrfs-device</a>(8) &lt;&gt;.</p> <h3>MAKING BLOCK GROUP LAYOUT MORE COMPACT</h3>
<p>The layout of block groups is not normally visible; most tools report only summarized numbers of free or used space, but there are still some hints provided.</p>
<p>Let's use the following real life example and start with the output:</p> 
<pre>$ btrfs filesystem df /path
Data, single: total=75.81GiB, used=64.44GiB
System, RAID1: total=32.00MiB, used=20.00KiB
Metadata, RAID1: total=15.87GiB, used=8.84GiB
GlobalReserve, single: total=512.00MiB, used=0.00B
</pre>
<p>Roughly calculating for data, <i>75G - 64G = 11G</i>, the used/total ratio is about <i>85%</i>. How can we can interpret that:</p> <ul> <li>chunks are filled by 85% on average, i.e. the <i>usage</i> filter with anything smaller than 85 will likely not affect anything</li> <li>in a more realistic scenario, the space is distributed unevenly, we can assume there are completely used chunks and the remaining are partially filled</li>
</ul><p>Compacting the layout could be used on both. In the former case it would spread data of a given chunk to the others and removing it. Here we can estimate that roughly 850 MiB of data have to be moved (85% of a 1 GiB chunk).</p>
<p>In the latter case, targeting the partially used chunks will have to move less data and thus will be faster. A typical filter command would look like:</p> 
<pre># btrfs balance start -dusage=50 /path
Done, had to relocate 2 out of 97 chunks
$ btrfs filesystem df /path
Data, single: total=74.03GiB, used=64.43GiB
System, RAID1: total=32.00MiB, used=20.00KiB
Metadata, RAID1: total=15.87GiB, used=8.84GiB
GlobalReserve, single: total=512.00MiB, used=0.00B
</pre>
<p>As you can see, the <i>total</i> amount of data is decreased by just 1 GiB, which is an expected result. Let's see what will happen when we increase the estimated usage filter.</p> 
<pre># btrfs balance start -dusage=85 /path
Done, had to relocate 13 out of 95 chunks
$ btrfs filesystem df /path
Data, single: total=68.03GiB, used=64.43GiB
System, RAID1: total=32.00MiB, used=20.00KiB
Metadata, RAID1: total=15.87GiB, used=8.85GiB
GlobalReserve, single: total=512.00MiB, used=0.00B
</pre>
<p>Now the used/total ratio is about 94% and we moved about <i>74G - 68G = 6G</i> of data to the remaining block groups, i.e. the 6GiB are now free of filesystem structures, and can be reused for new data or metadata block groups.</p>
<p>We can do a similar exercise with the metadata block groups, but this should not typically be necessary, unless the used/total ratio is really off. Here the ratio is roughly 50% but the difference as an absolute number is &quot;a few gigabytes&quot;, which can be considered normal for a workload with snapshots or reflinks updated frequently.</p> 
<pre># btrfs balance start -musage=50 /path
Done, had to relocate 4 out of 89 chunks
$ btrfs filesystem df /path
Data, single: total=68.03GiB, used=64.43GiB
System, RAID1: total=32.00MiB, used=20.00KiB
Metadata, RAID1: total=14.87GiB, used=8.85GiB
GlobalReserve, single: total=512.00MiB, used=0.00B
</pre>
<p>Just 1 GiB decrease, which possibly means there are block groups with good utilization. Making the metadata layout more compact would in turn require updating more metadata structures, i.e. lots of IO. As running out of metadata space is a more severe problem, it's not necessary to keep the utilization ratio too high. For the purpose of this example, let's see the effects of further compaction:</p> 
<pre># btrfs balance start -musage=70 /path
Done, had to relocate 13 out of 88 chunks
$ btrfs filesystem df .
Data, single: total=68.03GiB, used=64.43GiB
System, RAID1: total=32.00MiB, used=20.00KiB
Metadata, RAID1: total=11.97GiB, used=8.83GiB
GlobalReserve, single: total=512.00MiB, used=0.00B
</pre>
<h3>GETTING RID OF COMPLETELY UNUSED BLOCK GROUPS</h3>
<p>Normally the balance operation needs a work space, to temporarily move the data before the old block groups gets removed. If there's no work space, it ends with <i>no space left</i>.</p>
<p>There's a special case when the block groups are completely unused, possibly left after removing lots of files or deleting snapshots. Removing empty block groups is automatic since 3.18. The same can be achieved manually with a notable exception that this operation does not require the work space. Thus it can be used to reclaim unused block groups to make it available.</p> 
<pre># btrfs balance start -dusage=0 /path
</pre>
<p>This should lead to decrease in the <i>total</i> numbers in the <b>btrfs filesystem df</b> output.</p> <h2>EXIT STATUS</h2>
<p>Unless indicated otherwise below, all <b>btrfs balance</b> subcommands return a zero exit status if they succeed, and non zero in case of failure.</p>
<p>The <b>pause</b>, <b>cancel</b>, and <b>resume</b> subcommands exit with a status of <b>2</b> if they fail because a balance operation was not running.</p>
<p>The <b>status</b> subcommand exits with a status of <b>0</b> if a balance operation is not running, <b>1</b> if the command-line usage is incorrect or a balance operation is still running, and <b>2</b> on other errors.</p> <h2>AVAILABILITY</h2>
<p><b>btrfs</b> is part of btrfs-progs. Please refer to the documentation at &lt;https://btrfs.readthedocs.io&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-device/">btrfs-device</a>(8) &lt;&gt;</p>
