---
title: "btrfs-device(8)"
name: "btrfs-device"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-device/"
description: "btrfs-device – manage devices of btrfs filesystems"
---

<p>btrfs-device – manage devices of btrfs filesystems</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs device &lt;subcommand&gt; &lt;args&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>btrfs device</b> command group is used to manage devices of the btrfs filesystems.</p> <h2>DEVICE MANAGEMENT</h2>
<p>BTRFS filesystem can be created on top of single or multiple block devices. Devices can be then added, removed or replaced on demand. Data and metadata are organized in allocation profiles with various redundancy policies. There's some similarity with traditional RAID levels, but this could be confusing to users familiar with the traditional meaning. Due to the similarity, the RAID terminology is widely used in the documentation. See <a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt; for more details and the exact profile capabilities and constraints.</p>
<p>The device management works on a mounted filesystem. Devices can be added, removed or replaced, by commands provided by <b>btrfs device</b> and <b>btrfs replace</b>.</p>
<p>The profiles can be also changed, provided there's enough workspace to do the conversion, using the <b>btrfs balance</b> command and namely the filter <i>convert</i>.</p> <dl> 
<dt><b>Type</b></dt> 
<dd>The block group profile type is the main distinction of the information stored on the block device. User data are called <i>Data</i>, the internal data structures managed by filesystem are <i>Metadata</i> and <i>System</i>.</dd> 
<dt><b>Profile</b></dt> 
<dd>A profile describes an allocation policy based on the redundancy/replication constraints in connection with the number of devices. The profile applies to data and metadata block groups separately. E.g. <i>single</i>, <i>RAID1</i>.</dd> 
<dt><b>RAID level</b></dt> 
<dd>Where applicable, the level refers to a profile that matches constraints of the standard RAID levels. At the moment the supported ones are: RAID0, RAID1, RAID10, RAID5 and RAID6.</dd>
</dl><h2>TYPICAL USE CASES</h2> <h3>Starting with a single-device filesystem</h3>
<p>Assume we've created a filesystem on a block device <b>/dev/sda</b> with profile <i>single/single</i> (data/metadata), the device size is 50GiB and we've used the whole device for the filesystem. The mount point is <b>/mnt</b>.</p>
<p>The amount of data stored is 16GiB, metadata have allocated 2GiB.</p> <h3>Add new device</h3>
<p>We want to increase the total size of the filesystem and keep the profiles. The size of the new device <b>/dev/sdb</b> is 100GiB.</p> 
<pre>$ btrfs device add /dev/sdb /mnt
</pre>
<p>The amount of free data space increases by less than 100GiB, some space is allocated for metadata.</p> <h3>Convert to RAID1</h3>
<p>Now we want to increase the redundancy level of both data and metadata, but we'll do that in steps. Note, that the device sizes are not equal and we'll use that to show the capabilities of split data/metadata and independent profiles.</p>
<p>The constraint for RAID1 gives us at most 50GiB of usable space and exactly 2 copies will be stored on the devices.</p>
<p>First we'll convert the metadata. As the metadata occupy less than 50GiB and there's enough workspace for the conversion process, we can do:</p> 
<pre>$ btrfs balance start -mconvert=raid1 /mnt
</pre>
<p>This operation can take a while, because all metadata have to be moved and all block pointers updated. Depending on the physical locations of the old and new blocks, the disk seeking is the key factor affecting performance.</p>
<p>You'll note that the system block group has been also converted to RAID1, this normally happens as the system block group also holds metadata (the physical to logical mappings).</p>
<p>What changed:</p> <ul> <li>available data space decreased by 3GiB, usable roughly (50 - 3) + (100 - 3) = 144 GiB</li> <li>metadata redundancy increased</li>
</ul><p>In other words, the unequal device sizes allow for combined space for data yet improved redundancy for metadata. If we decide to increase redundancy of data as well, we're going to lose 50GiB of the second device for obvious reasons.</p> 
<pre>$ btrfs balance start -dconvert=raid1 /mnt
</pre>
<p>The balance process needs some workspace (i.e. a free device space without any data or metadata block groups) so the command could fail if there's too much data or the block groups occupy the whole first device.</p>
<p>The device size of <b>/dev/sdb</b> as seen by the filesystem remains unchanged, but the logical space from 50-100GiB will be unused.</p> <h3>Remove device</h3>
<p>Device removal must satisfy the profile constraints, otherwise the command fails. For example:</p> 
<pre>$ btrfs device remove /dev/sda /mnt
ERROR: error removing device '/dev/sda': unable to go below two devices on raid1
</pre>
<p>In order to remove a device, you need to convert the profile in this case:</p> 
<pre>$ btrfs balance start -mconvert=dup -dconvert=single /mnt
$ btrfs device remove /dev/sda /mnt
</pre>
<p><b>Warning:</b></p> <p>Do not run balance to convert from a profile with more redundancy to one with less redundancy in order to remove a failing device from a filesystem.</p><p>Balance is done by reading out the good metadata/data and write them into a new chunk. Thus it's possible the new chunk is written into the failing device.</p>
<p>Use <b>btrfs device replace</b> instead.</p>
<h2>SUBCOMMAND</h2> <dl> 
<dt><b>add [-Kf] &lt;device&gt; [&lt;device&gt;...] &lt;path&gt;</b></dt> 
<dd>Add device(s) to the filesystem identified by <i>path</i>. <p>If applicable, a whole device discard (TRIM) operation is performed prior to adding the device. A device with existing filesystem detected by <a href="/docs/linux/man/8-blkid/">blkid</a>(8) &lt;https://man7.org/linux/man-pages/man8/blkid.8.html&gt; will prevent device addition and has to be forced. Alternatively the filesystem can be wiped from the device using e.g. the <a href="/docs/linux/man/8-wipefs/">wipefs</a>(8) &lt;https://man7.org/linux/man-pages/man8/wipefs.8.html&gt; tool.</p> <p>The operation is instant and does not affect existing data. The operation merely adds the device to the filesystem structures and creates some block groups headers.</p> <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-K|--nodiscard</b></dt> 
<dd>do not perform discard (TRIM) by default</dd> 
<dt><b>-f|--force</b></dt> 
<dd>force overwrite of existing filesystem on the given disk(s)</dd>
</dl>

<dl> 
<dt><b>--enqueue</b></dt> 
<dd>wait if there's another exclusive operation running, otherwise continue</dd>
</dl>
<dl> 
<dt><b>remove [options] &lt;device&gt;|&lt;devid&gt; [&lt;device&gt;|&lt;devid&gt;...] &lt;path&gt;</b></dt> 
<dd>Remove device(s) from a filesystem identified by &lt;path&gt; <p>Device removal must satisfy the profile constraints, otherwise the command fails and cannot be enforced. The filesystem must be converted to profile(s) that would allow the removal. This can for example happen when going down from 2 devices to 1 and using the RAID1 profile. See the section Typical use cases &lt;btrfs-device//#man-device-typical-use-cases&gt;.</p> <p>The operation can take long as it needs to move all data from the device.</p> <p><b>Note:</b></p> </dd>
</dl> <p>It's possible to specify more than one device on the command line but the devices will be removed one by one, not at once. This means that the remaining devices to be deleted can be still used for writes. In that case there's a warning and safety timeout as this can be confusing and unexpected. The timeout can be overridden by option <i>--force</i>.</p><p>It is possible to delete the device that was used to mount the filesystem. The device entry in the mount table (<b>/proc/self/mounts</b>) will be replaced by another device name with the lowest device id.</p>
<p>If the filesystem is mounted in degraded mode (<i>-o degraded</i>), special term <i>missing</i> can be used for <i>device</i>. In that case, the first device that is described by the filesystem metadata, but not present at the mount time will be removed.</p>
<p><b>Note:</b></p> <p>In most cases, there is only one missing device in degraded mode, otherwise mount fails. If there are two or more devices missing (e.g. possible in RAID6), you need specify <i>missing</i> as many times as the number of missing devices to remove all of them.</p><p><b>Options</b></p> <dl> 
<dt><b>--enqueue</b></dt> 
<dd>wait if there's another exclusive operation running, otherwise continue</dd> 
<dt><b>--force</b></dt> 
<dd>skip the safety timeout when there are multiple devices for removal, this does not force removing devices that would break the profile constraints</dd>
</dl>
<dl> 
<dt><b>delete &lt;device&gt;|&lt;devid&gt; [&lt;device&gt;|&lt;devid&gt;...] &lt;path&gt;</b></dt> 
<dd>Alias of remove kept for backward compatibility</dd> 
<dt><b>replace &lt;command&gt; [options] &lt;path&gt;</b></dt> 
<dd>Alias of whole command group <i>btrfs replace</i> for convenience. See <a href="/docs/linux/man/8-btrfs-replace/">btrfs-replace</a>(8) &lt;&gt;.</dd> 
<dt><b>ready &lt;device&gt;</b></dt> 
<dd>Wait until all devices of a multiple-device filesystem are scanned and registered within the kernel module. This is to provide a way for automatic filesystem mounting tools to wait before the mount can start. The device scan is only one of the preconditions and the mount can fail for other reasons. Normal users usually do not need this command and may safely ignore it.</dd> 
<dt><b>scan [options] [&lt;device&gt; [&lt;device&gt;...]]</b></dt> 
<dd>Scan devices for a btrfs filesystem and register them with the kernel module. This allows mounting multiple-device filesystem by specifying just one from the whole group. <p>If no devices are passed, all block devices that blkid reports to contain btrfs are scanned.</p> <p>The options <i>--all-devices</i> or <i>-d</i> can be used as a fallback in case blkid is not available. If used, behavior is the same as if no devices are passed.</p> <p>The command can be run repeatedly. Devices that have been already registered remain as such. Reloading the kernel module will drop this information. There's an alternative way of mounting multiple-device filesystem without the need for prior scanning. See the mount option device (in btrfs-man5) &lt;btrfs-man5//#mount-option-device&gt;.</p> <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-d|--all-devices</b></dt> 
<dd>Enumerate and register all devices, use as a fallback in case blkid is not available.</dd> 
<dt><b>-u|--forget</b></dt> 
<dd>Unregister a given device or all stale devices if no path is given, the device must be unmounted otherwise it's an error.</dd>
</dl>
<dl> 
<dt><b>stats [options] &lt;path&gt;|&lt;device&gt;|&lt;file&gt;</b></dt> 
<dd>Read and print the device IO error statistics for all devices of the given filesystem identified by <i>path</i> or for a single <i>device</i> or <i>file</i> (the offline mode, unmounted filesystem). <p>When the filesystem is mounted the <i>path</i> is expected to be a directory and the stats are read using an ioctl and can be reset or checked. Same for a block <i>device</i> of a mounted filesystem.</p> <p>For an offline mode the path must be a file image or a block device, the option <i>--offline</i> is mandatory. As it's read-only access the option <i>--reset</i> does not work.</p> <p>See section DEVICE STATS for more information about the reported statistics and the meaning.</p> <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-z|--reset</b></dt> 
<dd>Print the stats and reset the values to zero afterwards. Does not work in offline mode.</dd> 
<dt><b>-c|--check</b></dt> 
<dd>Check if the stats are all zeros and return 0 if it is so. Set bit 6 of the return code if any of the statistics is no-zero. The error values is 65 if reading stats from at least one device failed, otherwise it's 64.</dd>
</dl>

<dl> 
<dt><b>--offline</b></dt> 
<dd>Read the stats from the file image or directly from block device.</dd> 
<dt><b>-T</b></dt> 
<dd>Print stats in a tabular form, devices as rows and stats as columns</dd>
</dl>
<dl> 
<dt><b>usage [options] &lt;path&gt; [&lt;path&gt;...]::</b></dt> 
<dd>Show detailed information about internal allocations on devices. <p>The level of detail can differ if the command is run under a regular or the root user (due to use of restricted ioctls). The first example below is for normal user (warning included) and the next one with root on the same filesystem:</p> </dd>
</dl> 
<pre>WARNING: cannot read detailed chunk info, per-device usage will not be shown, run as root
/dev/sdc1, ID: 1
   Device size:           931.51GiB
   Device slack:              0.00B
   Unallocated:           931.51GiB
/dev/sdc1, ID: 1
   Device size:           931.51GiB
   Device slack:              0.00B
   Data,single:           641.00GiB
   Data,RAID0/3:            1.00GiB
   Metadata,single:        19.00GiB
   System,single:          32.00MiB
   Unallocated:           271.48GiB
</pre>

<ul> <li><i>Device size</i> -- size of the device as seen by the filesystem (may be different than actual device size)</li> <li><i>Device slack</i> -- portion of device not used by the filesystem but still available in the physical space provided by the device, e.g. after a device shrink</li> <li><i>Data,single</i>, <i>Metadata,single</i>, <i>System,single</i> -- in general, list of block group type (Data, Metadata, System) and profile (single, RAID1, ...) allocated on the device</li> <li><i>Data,RAID0/3</i> -- in particular, striped profiles RAID0/RAID10/RAID5/RAID6 with the number of devices on which the stripes are allocated, multiple occurrences of the same profile can appear in case a new device has been added and all new available stripes have been used for writes</li> <li><i>Unallocated</i> -- remaining space that the filesystem can still use for new block groups</li>
</ul>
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
<p>If conflicting options are passed, the last one takes precedence.</p><h2>DEVICE STATS</h2>
<p>The device stats keep persistent record of several error classes related to doing IO. The current values are printed at mount time and updated during filesystem lifetime or from a scrub run.</p> 
<pre>$ btrfs device stats /dev/sda3
[/dev/sda3].write_io_errs   0
[/dev/sda3].read_io_errs    0
[/dev/sda3].flush_io_errs   0
[/dev/sda3].corruption_errs 0
[/dev/sda3].generation_errs 0
</pre>
<dl> 
<dt><b>write_io_errs</b></dt> 
<dd>Failed writes to the block devices, means that the layers beneath the filesystem were not able to satisfy the write request.</dd> 
<dt><b>read_io_errs</b></dt> 
<dd>Read request analogy to write_io_errs.</dd> 
<dt><b>flush_io_errs</b></dt> 
<dd>Number of failed writes with the <i>FLUSH</i> flag set. The flushing is a method of forcing a particular order between write requests and is crucial for implementing crash consistency. In case of btrfs, all the metadata blocks must be permanently stored on the block device before the superblock is written.</dd> 
<dt><b>corruption_errs</b></dt> 
<dd>A block checksum mismatched or a corrupted metadata header was found.</dd> 
<dt><b>generation_errs</b></dt> 
<dd>The block generation does not match the expected value (e.g. stored in the parent node).</dd>
</dl><p>Since kernel 5.14 the device stats are also available in textual form in <b>/sys/fs/btrfs/FSID/devinfo/DEVID/error_stats</b>.</p> <h2>EXIT STATUS</h2>
<p><b>btrfs device</b> returns a zero exit status if it succeeds. Non zero is returned in case of failure.</p>
<p>If the <i>-c</i> option is used, <i>btrfs device stats</i> will add 64 to the exit status if any of the error counters is non-zero.</p> <h2>AVAILABILITY</h2>
<p><b>btrfs</b> is part of btrfs-progs. Please refer to the documentation at &lt;https://btrfs.readthedocs.io&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-btrfs-balance/">btrfs-balance</a>(8) &lt;&gt; <a href="/docs/linux/man/8-btrfs-device/">btrfs-device</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-replace/">btrfs-replace</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;</p>
