---
title: "btrfs-scrub(8)"
name: "btrfs-scrub"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-scrub/"
description: "btrfs-scrub – scrub btrfs filesystem, verify block checksums"
---

<p>btrfs-scrub – scrub btrfs filesystem, verify block checksums</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs scrub &lt;subcommand&gt; &lt;args&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Scrub is a validation pass over all filesystem data and metadata that detects data checksum errors, basic super block errors, basic metadata block header errors, and disk read errors.</p>
<p>Scrub is done on a per-device base, if a device is specified to <b>btrfs scrub start</b>, then only that device will be scrubbed. Although btrfs will also try to read other device to find a good copy, if the mirror on that specified device failed to be read or pass verification.</p>
<p>If a path of btrfs is specified to <b>btrfs scrub start</b>, btrfs will scrub all devices in parallel.</p>
<p>On filesystems that use replicated block group profiles (e.g. RAID1), read-write scrub will also automatically repair any damage by copying verified good data from one of the other replicas.</p>
<p>Such automatic repair is also carried out when reading metadata or data from a read-write mounted filesystem.</p>
<p><b>Warning:</b></p> <p>As currently implemented, setting the <b>NOCOW</b> file attribute (by <b>chattr +C</b>) on a file implicitly enables <b>NODATASUM</b>. This means that while metadata for these files continues to be validated and corrected by scrub, the actual file data is not.</p><p>Furthermore, btrfs does not currently mark missing or failed disks as unreliable, so will continue to load-balance reads to potentially damaged replicas. This is not a problem normally because damage is detected by checksum validation, but because <b>NOCOW</b> files are not protected by checksums, btrfs has no idea which mirror is good thus it can return the bad contents to the user space tool.</p>
<p>Detecting and recovering from such failure requires manual intervention.</p>
<p>Notably, systemd sets +C on journals by default &lt;https://github.com/systemd/systemd/commit/11689d2a021d95a8447d938180e0962cd9439763&gt;, and libvirt ≥ 6.6 sets +C on storage pool directories by default &lt;https://www.libvirt.org/news.html#v6-6-0-2020-08-02&gt;. Other applications or distributions may also set <b>+C</b> to try to improve performance.</p>
<p><b>Note:</b></p> <p>Scrub is not a filesystem checker (fsck, <a href="/docs/linux/man/8-btrfs-check/">btrfs-check</a>(8) &lt;&gt;). It can only detect filesystem damage using the checksum validation, and it can only repair filesystem damage by copying from other known good replicas.</p><p><a href="/docs/linux/man/8-btrfs-check/">btrfs-check</a>(8) &lt;&gt; performs more exhaustive checking and can sometimes be used, with expert guidance, to rebuild certain corrupted filesystem structures in the absence of any good replica.</p>
<p><b>Note:</b></p> <p>Read-only scrub on a read-write filesystem will cause some writes into the filesystem.</p><p>This is due to the design limitation to prevent race between marking block group read-only and writing back block group items.</p>
<p>To avoid any writes from scrub, one has to run read-only scrub on read-only filesystem.</p>
<p><b>Note:</b></p> <p>Scrub can be interrupted by various events after v6.19 kernel, including but not limited to power management suspend/hibernate, filesystem freezing, cgroup freezing (utilized by systemd for slice freezing) and pending signals.</p><p>The running scrub will be cancelled after such interruption, and can be resumed by <b>btrfs scrub resume</b> command.</p>
<p>The user is supposed to run it manually or via a periodic system service. The recommended period is a month but it could be less. The estimated device bandwidth utilization is about 80% on an idle filesystem.</p>
<p>The scrubbing status is recorded in <b>/var/lib/btrfs/</b> in textual files named <i>scrub.status.UUID</i> for a filesystem identified by the given UUID. (Progress state is communicated through a named pipe in file <i>scrub.progress.UUID</i> in the same directory.) The status file is updated every 5 seconds. A resumed scrub will continue from the last saved position.</p>
<p>Scrub can be started only on a mounted filesystem, though it's possible to scrub only a selected device. See btrfs scrub start for more.</p> <h3>Bandwidth and IO limiting</h3>
<p><b>Note:</b></p> <p>The <a href="/docs/linux/man/1-ionice/">ionice</a>(1) &lt;https://man7.org/linux/man-pages/man1/ionice.1.html&gt; may not be generally supported by all IO schedulers and the options to <b>btrfs scrub start</b> may not work as expected.</p><p>In the past when the CFQ IO scheduler &lt;https://en.wikipedia.org/wiki/Completely_fair_queueing&gt; was generally used the <a href="/docs/linux/man/1-ionice/">ionice</a>(1) &lt;https://man7.org/linux/man-pages/man1/ionice.1.html&gt; syscalls set the priority to <i>idle</i> so the IO would not interfere with regular IO. Since the kernel 5.0 the CFQ is not available.</p>
<p>The IO scheduler known to support that is BFQ &lt;https://docs.kernel.org/block/bfq-iosched.html&gt;, but first read the documentation before using it!</p>
<p>For other commonly used schedulers like mq-deadline &lt;https://docs.kernel.org/block/blk-mq.html&gt; it's recommended to use <i>cgroup2 IO controller</i> which could be managed by e.g. <i>systemd</i> (documented in <b>systemd.resource-control</b>). However, starting scrub like that is not yet completely straightforward. The IO controller must know the physical device of the filesystem and create a slice so all processes started from that belong to the same accounting group.</p> 
<pre>$ systemd-run -p &quot;IOReadBandwidthMax=/dev/sdx 10M&quot; btrfs scrub start -B /
</pre>
<p>Since linux 5.14 it's possible to set the per-device bandwidth limits in a BTRFS-specific way using files <b>/sys/fs/btrfs/FSID/devinfo/DEVID/scrub_speed_max</b>. This setting is not persistent, lasts until the filesystem is unmounted. Currently set limits can be displayed by command btrfs scrub limit.</p> 
<pre>$ echo 100m &gt; /sys/fs/btrfs/9b5fd16e-1b64-4f9b-904a-74e74c0bbadc/devinfo/1/scrub_speed_max
$ btrfs scrub limit /
UUID: 9b5fd16e-1b64-4f9b-904a-74e74c0bbadc
Id      Limit      Path
--  ---------  --------
 1  100.00MiB  /dev/sdx
</pre>
<h2>SUBCOMMAND</h2> <dl> 
<dt><b>cancel &lt;path&gt;|&lt;device&gt;</b></dt> 
<dd>If a scrub is running on the filesystem identified by <i>path</i> or <i>device</i>, cancel it. <p>If a <i>device</i> is specified, the corresponding filesystem is found and <b>btrfs scrub cancel</b> behaves as if it was called on that filesystem. The progress is saved in the status file so <b>btrfs scrub resume</b> can continue from the last position.</p> </dd>
</dl><dl> 
<dt><b>limit [options] &lt;path&gt;</b></dt> 
<dd>Show or set scrub limits on devices of the given filesystem. <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-d|--devid DEVID</b></dt> 
<dd>select the device by DEVID to apply the limit</dd> 
<dt><b>-l|--limit SIZE</b></dt> 
<dd>set the limit of the device to SIZE (size units with suffix), or 0 to reset to <i>unlimited</i></dd> 
<dt><b>-a|--all</b></dt> 
<dd>apply the limit to all devices</dd>
</dl>

<dl> 
<dt><b>--raw</b></dt> 
<dd>print all numbers raw values in bytes without the <i>B</i> suffix</dd> 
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
<dt><b>resume [-BdqrR] &lt;path&gt;|&lt;device&gt;</b></dt> 
<dd>Resume a cancelled or interrupted scrub on the filesystem identified by <i>path</i> or on a given <i>device</i>. The starting point is read from the status file if it exists. <p>This does not start a new scrub if the last scrub finished successfully.</p> <p><b>Options</b></p> <p>see <b>scrub start</b>.</p> </dd>
</dl><dl> 
<dt><b>start [options] &lt;path&gt;|&lt;device&gt;</b></dt> 
<dd>Start a scrub on all devices of the mounted filesystem identified by <i>path</i> or on a single <i>device</i>. If a scrub is already running, the new one will not start. A device of an unmounted filesystem cannot be scrubbed this way. <p>Without options, scrub is started as a background process. The automatic repairs of damaged copies are performed by default for block group profiles with redundancy. No-repair can be enabled by option <i>-r</i>.</p> <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-B</b></dt> 
<dd>do not background and print scrub statistics when finished</dd> 
<dt><b>-d</b></dt> 
<dd>print separate statistics for each device of the filesystem (<i>-B</i> only) at the end</dd> 
<dt><b>-r</b></dt> 
<dd>run in read-only mode, do not attempt to correct anything, can be run on a read-only filesystem <p>Note that a read-only scrub on a read-write filesystem can still cause writes into the filesystem due to some internal limitations. Only a read-only scrub on a read-only filesystem can avoid writes from scrub.</p> </dd> 
<dt><b>-R</b></dt> 
<dd>raw print mode, print full data instead of summary</dd> 
<dt><b>--limit</b><i> &lt;limit&gt;</i></dt> 
<dd>set the scrub throughput limit for each device. <p>If the scrub is for the whole filesystem, it's the same as <b>btrfs scrub limit --all --limit &lt;value&gt;</b>. If the scrub is for a single device, it's the same as <b>btrfs scrub limit --devid &lt;devid&gt; -l &lt;value&gt;</b>.</p> <p>The value is bytes per second, and accepts the usual KMGT suffixes. After the scrub is finished, the throughput limit will be reset to the old value of each device.</p> </dd> 
<dt><b>-f</b></dt> 
<dd>force starting new scrub even if a scrub is already running, this can useful when scrub status file is damaged and reports a running scrub although it is not, but should not normally be necessary</dd>
</dl>
<p><b>Deprecated options</b></p>
<p>The priority settings work only with certain schedulers, in particular they <i>don't</i> work with the most common one <i>mq-deadline</i>.</p> <dl> 
<dt><b>-c</b><i> &lt;ioprio_class&gt;</i></dt> 
<dd>set IO priority class (see <a href="/docs/linux/man/1-ionice/">ionice</a>(1) &lt;https://man7.org/linux/man-pages/man1/ionice.1.html&gt; manual page) if the IO scheduler configured for the device supports ionice. This is only supported by BFQ or Kyber but is <i>not</i> supported by mq-deadline. Please read the section about IO limiting &lt;btrfs-scrub//#scrub-io-limiting&gt;.</dd> 
<dt><b>-n</b><i> &lt;ioprio_classdata&gt;</i></dt> 
<dd>set IO priority classdata (see <a href="/docs/linux/man/1-ionice/">ionice</a>(1) &lt;https://man7.org/linux/man-pages/man1/ionice.1.html&gt; manpage)</dd> 
<dt><b>-q</b></dt> 
<dd>(deprecated) alias for global <i>-q</i> option</dd>
</dl>
<dl> 
<dt><b>status [options] &lt;path&gt;|&lt;device&gt;</b></dt> 
<dd>Show status of a running scrub for the filesystem identified by <i>path</i> or for the specified <i>device</i>. <p>If no scrub is running, show statistics of the last finished or cancelled scrub for that filesystem or device. The status is read from the file located in <b>/var/lib/btrfs</b>.</p> <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-d</b></dt> 
<dd>print separate statistics for each device of the filesystem</dd> 
<dt><b>-R</b></dt> 
<dd>print all raw statistics without postprocessing as returned by the status ioctl</dd> 
<dt><b>--raw</b></dt> 
<dd>print all numbers raw values in bytes without the <i>B</i> suffix</dd> 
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
<p>A status on a filesystem without any error looks like the following:</p> 
<pre># btrfs scrub start /
# btrfs scrub status /
UUID:             76fac721-2294-4f89-a1af-620cde7a1980
Scrub started:    Wed Apr 10 12:34:56 2023
Status:           running
Duration:         0:00:05
Time left:        0:00:05
ETA:              Wed Apr 10 12:35:01 2023
Total to scrub:   28.32GiB
Bytes scrubbed:   13.76GiB  (48.59%)
Rate:             2.75GiB/s
Error summary:    no errors found
</pre>
<p>With some errors found:</p> 
<pre>Error summary:    csum=72
  Corrected:      2
  Uncorrectable:  72
  Unverified:     0
</pre>

<ul> <li><i>Corrected</i> -- number of bad blocks that were repaired from another copy</li> <li><i>Uncorrectable</i> -- errors detected at read time but not possible to repair from other copy</li> <li><i>Unverified</i> -- transient errors, first read failed but a retry succeeded, may be affected by lower layers that group or split IO requests</li> <li><i>Error summary</i> -- followed by a more detailed list of errors found</li>
</ul> <ul> <li><i>csum</i> -- checksum mismatch</li> <li><i>super</i> -- super block errors, unless the error is fixed immediately, the next commit will overwrite superblock</li> <li><i>verify</i> -- metadata block header errors</li> <li><i>read</i> -- blocks can't be read due to IO errors</li>
</ul>
<p>It's possible to set a per-device limit via file <b>sysfs/fs/btrfs/FSID/devinfo/scrub_speed_max</b>. In that case the limit is printed on the <i>Rate:</i> line if option <i>-d</i> is specified, or without it on a single-device filesystem. Read more about tat in section about scrub IO limiting &lt;btrfs-scrub//#scrub-io-limiting&gt;.</p> 
<pre>Rate:             989.0MiB/s (limit 1.0G/s)
</pre>
<p>On a multi-device filesystem with at least one device limit the overall stats cannot print the limit without <i>-d</i> so there's a not that some limits are set:</p> 
<pre>Rate:             36.37MiB/s (some device limits set)
</pre>
<h2>EXIT STATUS</h2>
<p><b>btrfs scrub</b> returns a zero exit status if it succeeds. Non zero is returned in case of failure:</p> <dl> 
<dt><b>1</b></dt> 
<dd>scrub couldn't be performed</dd> 
<dt><b>2</b></dt> 
<dd>there is nothing to resume</dd> 
<dt><b>3</b></dt> 
<dd>scrub found uncorrectable errors</dd>
</dl><h2>AVAILABILITY</h2>
<p><b>btrfs</b> is part of btrfs-progs. Please refer to the documentation at &lt;https://btrfs.readthedocs.io&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;</p>
