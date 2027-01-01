---
title: "lfs-df(1)"
name: "lfs-df"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-df/"
description: "lfs-df – report Lustre filesystem disk usage"
---

<p>lfs-df – report Lustre filesystem disk usage</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs df</code></td> <td>[<b>-i</b>] [<b>-h</b>|<b>-H</b>] [<b>--lazy</b>|<b>-l</b>] [<b>--no-header</b>|<b>-N</b>] [<b>--only-summary</b>|<b>-s</b>] [<b>--output</b>|<b>-u</b> <i>FIELD_LIST</i>] [<b>--pool</b>|<b>-p</b> <i>FSNAME</i>[.<i>POOL</i>]] [<b>--mdt</b>|<b>-m</b>] [<b>--ost</b>|<b>-o</b>] [<b>--verbose</b>|<b>-v</b>] [<i>path</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lfs df</b> displays filesystem usage information by default for each Lustre filesystem currently mounted on that node, or for the filesystem that contains <i>PATH</i> if given. It displays the current usage and totals for each MDT and OST separately, as well as a per-filesystem summary that matches <b><a href="/docs/linux/man/1-df/">df</a></b>(1) output for each filesystem.</p>
<p>By default <b>lfs df</b> reports the <i>SPACE</i> usage of the OSTs (the MDT space usage is shown only for reference). With <b>-i</b> it reports the <i>INODE</i> (object) usage for each target and in the summary. For ZFS-backed targets, the <b>IUsed</b> count accurately reflects the number of in-use objects on each target, but the <b>Inodes</b> total and <b>Free</b> inode counts are <i>ESTIMATED</i> based on the current average (mean) space used per object on each target, and may fluctuate over time to reflect the current usage pattern of the target. The estimate becomes more accurate as the target becomes more full, assuming the usage pattern is consistent.</p>
<p><b>lfs df</b> may also report additional target status as the last column in the display, if there are issues with that target. States include:</p> <dl> 
<dt><b>D: degraded</b></dt> 
<dd>The target has a failed drive in the RAID device, or is undergoing RAID reconstruction. This state is marked on the server automatically for ZFS targets via <b>zed</b>(8), or a (user-supplied) script that monitors the target device and sets <b>'lctl set_param obdfilter.</b><i>TARGET</i><b>.degraded=1'</b> on the OST. This target will be avoided for new allocations, but will still be used for existing files located there or if there are not enough non-degraded OSTs to make up a widely-striped file.</dd> 
<dt><b>N: no-create</b></dt> 
<dd>The target is configured to deny new OST object creation by the <b>'lctl set_param obdfilter.</b><i>FSNAME</i><b>-OST</b><i>XXXX</i><b>.no_create=1'</b> option, or new subdirectory creation by the <b>'lctl set_param obdfilter.</b><i>FSNAME</i><b>-MDT</b><i>XXXX</i><b>.no_create=1'</b> parameter or <b>'-o no_create'</b> mount option. This can be used to add an OST or MDT to the filesystem without allowing objects to be allocated on it yet, or for other reasons.</dd> 
<dt><b>R: read-only</b></dt> 
<dd>The target filesystem is marked read-only due to filesystem corruption detected by ldiskfs or ZFS. No modifications are allowed on this OST, and it needs to have <b><a href="/docs/linux/man/8-e2fsck/">e2fsck</a></b>(8) or <b><a href="/docs/linux/man/8-zpool/">zpool</a></b>(8)<b> scrub</b> run to repair the underlying filesystem.</dd> 
<dt><b>S: out-of-space</b></dt> 
<dd>The target filesystem has less than the minimum required free space and will not be used for new object allocations until it has more free space.</dd> 
<dt><b>I: out-of-inodes</b></dt> 
<dd>The target filesystem has less than the minimum required free inodes and will not be used for new object allocations until it has more free inodes.</dd> 
<dt><b>f: flash</b></dt> 
<dd>The target filesystem is using a flash (non-rotational) storage device. This lower-case status is only shown in conjunction with the <b>-v</b> option, since it is not an error condition.</dd>
</dl> <h2>OPTIONS</h2>
<p>The various options supported by <b>lfs df</b> are listed and explained below:</p>
<dl> 
<dt><b>-h</b>, <b>--human-readable</b></dt> 
<dd>Print output in a human readable format (e.g. 16.3T, 4.25P). Suffixes are base-2 units (i.e. 1 GiB = 1024 MiB).</dd> 
<dt><b>-H</b>, <b>--si</b></dt> 
<dd>Like <b>-h</b>, but suffixes are SI base-10 units (i.e. 1 GB = 1000 MB).</dd> 
<dt><b>-i</b>, <b>--inodes</b></dt> 
<dd>Print information about the inode usage and totals for the MDTs and OSTs rather than space usage. Note that the <b>Inodes</b> total, <b>IUsed</b>, and <b>IFree</b> counts typically reflect the <i>SUM</i> of values from the MDTs. If the total number of objects available on the OSTs is smaller (factoring in the filesystem default <b>stripe_count</b>, as one OST object is used for each stripe in a file) then the reported <b>Inodes</b> and <b>IFree</b> values will be reduced to reflect the <i>MINIMUM</i> number of files that could potentially be created with the default stripe count. The actual total number of files that can be created may be different.</dd> 
<dt><b>-l</b>, <b>--lazy</b></dt> 
<dd>Do not attempt to contact any OST or MDT not currently connected to the client. This avoids blocking the <b>lfs df</b> output if a target is offline or unreachable, and only returns the space on OSTs that can currently be accessed.</dd> 
<dt><b>-m</b>, <b>--mdt</b>[=<b><i>INDEX</i>]</b></dt> 
<dd>Filter output to show information on <b>MDT</b> devices. If <i>INDEX</i> is specified, it must be attached to the option without a space, like &quot;-m<i>INDEX</i>&quot; or &quot;--mdt=<i>INDEX</i>&quot;. For example: &quot;-m0&quot; or &quot;--mdt=0&quot;. Can be used with <b>-o</b> to show both types of devices, which is equivalent to having neither option.</dd> 
<dt><b>-N</b>, <b>--no-header</b></dt> 
<dd>Suppress column headers in the output. This is useful for scripting and automation where only the data values are needed without the header line. When combined with <b>--output</b>, <b>--ost</b>, and <b>--mdt</b>, this allows for clean extraction of specific field values.</dd> 
<dt><b>-s</b>, <b>--only-summary</b></dt> 
<dd>Display only the filesystem summary line without showing individual MDT and OST entries. This provides a consolidated view of the total filesystem usage, Useful for monitoring scripts that only need overall filesystem statistics.</dd> 
<dt><b>-o</b>, <b>--ost</b>[=<b><i>INDEX</i>]</b></dt> 
<dd>Filter output to show information on <b>OST</b> devices. If <i>INDEX</i> is specified, it must be attached to the option without a space, like &quot;-o<i>INDEX</i>&quot; or &quot;--ost=<i>INDEX</i>&quot;. For example: &quot;-o0&quot; or &quot;--ost=0&quot;. Can be used with <b>-m</b> to show both types of devices, which is equivalent to having neither option.</dd> 
<dt><b>-u</b>, <b>--output=</b><i>FIELD_LIST</i></dt> 
<dd>Print only the specified fields in a customizable format. This allows printing only specific fields, avoiding the need for complex <b><a href="/docs/linux/man/1-awk/">awk</a></b>(1) or <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) parsing to extract values in test scripts and automation. Headers are shown when no specific OST or MDT index is specified. When a specific target index is given (e.g., <b>-o0</b> or <b>-m1</b>), headers are suppressed for easier scripting. Field aliases are provided to match the column headings reported by <b><a href="/docs/linux/man/1-df/">df</a></b>(1). Available fields include:</dd>
</dl> <dl> 
<dt><b>source</b></dt> 
<dd>(alias <b>device</b>) Display the UUID of the target device.</dd> 
<dt><b>size</b></dt> 
<dd>(alias <b>total</b>, <b>btotal</b>) Display the total block space available (in KiB by default).</dd> 
<dt><b>used</b></dt> 
<dd>(alias <b>bused</b>) Display the used block space (in KiB by default).</dd> 
<dt><b>free</b></dt> 
<dd>(alias <b>bfree</b>) Display the free block space (in KiB by default).</dd> 
<dt><b>avail</b></dt> 
<dd>(alias <b>bavail</b>) Display the available block space (in KiB by default).</dd> 
<dt><b>pcent</b></dt> 
<dd>(alias <b>usepct</b>, <b>bpct</b>, <b>pct</b>) Display the percentage of used block space.</dd> 
<dt><b>itotal</b></dt> 
<dd>(alias <b>inodes</b>) Display the total number of inodes (in KiB by default).</dd> 
<dt><b>iused</b></dt> 
<dd>Display the number of used inodes (in KiB by default).</dd> 
<dt><b>iavail</b></dt> 
<dd>(alias <b>ifree</b>) Display the number of free inodes (in KiB by default).</dd> 
<dt><b>ipcent</b></dt> 
<dd>(alias <b>iusepct</b>, <b>ipct</b>) Display the percentage of used inodes.</dd> 
<dt><b>domain</b></dt> 
<dd>Display the failure-domain.</dd> 
<dt><b>target</b></dt> 
<dd>Display the mount point path.</dd> 
<dt><b>state</b></dt> 
<dd>Display the target os_state flags.</dd>
<dd>Fields are displayed in the order specified in <i>FIELD_LIST</i>. When using <b>--output</b>, both block and inode fields can be mixed in the same command, allowing users to see comprehensive statistics in a single view.</dd></dl>
<dl> 
<dt><b>-p</b>, <b>--pool=</b>[<b><i>fsname</i></b>.]<b><i>pool</i></b></dt> 
<dd>Limit the usage to report only MDTs and OSTs that are in the specified <i>POOL</i>. If multiple filesystems are mounted, list OSTs in <i>POOL</i> for every filesystem, or limit the display to only a pool for a specific filesystem if <i>FSNAME.POOL</i> is given. Specifying both the fsname and pool like: <br/> <b>lfs df --pool=</b><i>FSNAME.POOL</i> <br/> is equivalent to specifying the mountpoint for the given <i>FSNAME</i>: <br/> <b>lfs df --pool=</b><i>pool /mnt/FSNAME</i></dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Show deactivated MDTs and OSTs in the listing, along with any additional status flags for each MDT and OST. By default, any MDTs and OSTs that are deactivated by the administrator are not shown. However, targets that are only temporarily inaccessible are still shown.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Lists space usage per OST and MDT for the <b>testfs</b> filesystem in human readable format:</p> <pre><b># lfs df -hv /mnt/testfs</b>
UUID                 bytes  Used   Avail Use% Mounted on
testfs-MDT0000_UUID  13.0G  1.2G   11.0G  10% /testfs[MDT:0]
testfs-OST0000_UUID   3.6T  2.9T  585.7G  84% /testfs[OST:0]
testfs-OST0001_UUID   3.6T  3.1T  472.5G  87% /testfs[OST:1] D
testfs-OST0002_UUID   3.6T  3.0T  570.3G  84% /testfs[OST:2] DR
OST0003           : inactive device
testfs-OST0006_UUID   5.4T  4.9T  417.8G  92% /testfs[OST:3]</pre>
<pre>filesystem_summary:  16.2T 13.8T    2.0T  88% /testfs
</pre> <p>The above example output shows that <b>OST0003</b> is currently temporarily inactive or offline, while <b>OST0004</b> and <b>OST0005</b> are not shown at all, either because they are marked permanently offline by the administrator (via <b>lctl set_param -P osc.testfs-OST000[45].active=0</b>) or they were never added to the filesystem. The <b>testfs-OST0001</b> and <b>testfs-OST0002</b> targets are currently marked <b>D</b>egraded (perhaps they both share the same underlying storage controller), while <b>testfs-OST0002</b> is also marked <b>R</b>ead-only, after detecting non-recoverable corruption in the backing filesystem.</p>
<p>List inode usage per OST and MDT for all mounted Lustre filesystems:</p> <pre><b># lfs df -iH</b>
UUID                Inodes  IUsed  IFree IUse% Mounted on
testfs-MDT0000_UUID 932.2k 884.6k  47.6k  95% /testfs[MDT:0]
testfs-OST0000_UUID 267.5k 179.6k  87.8k  67% /testfs[OST:0]
testfs-OST0001_UUID 268.9k 173.5k  95.4k  64% /testfs[OST:1] D
testfs-OST0002_UUID 267.5k 169.6k  97.9k  63% /testfs[OST:2] DR
OST0003           : inactive device
testfs-OST0006_UUID 426.1k 377.4k  48.7k  88% /testfs[OST:3]</pre>
<pre>filesystem_summary: 932.1k 884.6k  47.6k  95% /testfs
</pre> <p>List space usage for only the <b>ssd</b> pool of the <b>testfs</b> filesystem:</p> <pre><b># lfs df --pool ssd /mnt/testfs</b>
</pre> <p>List all MDTs and OSTs for the <b>testfs</b> filesystem, even if not currently connected:</p> <pre><b># lfs df -v /mnt/testfs</b>
</pre> <p>List space usage for only OST index 1 of the <b>testfs</b> filesystem:</p> <pre><b># lfs df -o1 /mnt/testfs</b>
</pre> <p>Display custom fields showing both block and inode statistics:</p> <pre><b># lfs df --output=source,size,used,itotal,iused -h /mnt/lustre</b>
UUID                       bytes        Used      Inodes       IUsed
lustre-MDT0000_UUID       122.1M        1.6M       97.7K         275
lustre-OST0000_UUID       305.8M        1.4M       97.7K         302
lustre-OST0001_UUID       305.8M        1.4M       97.7K         302
filesystem_summary:       611.5M        2.7M       97.7K         275
</pre> <p>Display only available space and usage percentages:</p> <pre><b># lfs df --output=source,avail,pcent,iavail,ipcent /mnt/lustre</b>
UUID                   Available Use%       IFree IUse%
lustre-MDT0000_UUID       112156   2%       99725   1%
lustre-OST0000_UUID       284544   1%       99698   1%
lustre-OST0001_UUID       284544   1%       99698   1%
filesystem_summary:       569088   1%       99725   1%
</pre> <p>Display filesystem summary with custom field order:</p> <pre><b># lfs df --output=pcent,avail,used,size,target /mnt/lustre</b>
Use%   Available        Used   1K-blocks Mounted on
  2%      112156        1664      125056 /mnt/lustre[MDT:0]
  1%      284544        1400      313104 /mnt/lustre[OST:0]
  1%      284544        1400      313104 /mnt/lustre[OST:1]</pre>
<pre>  1%      569088        2800      626208 /mnt/lustre
</pre> <p>Single field output with headers (all targets):</p> <pre><b># lfs df --output=avail /mnt/lustre</b>
Available
    112156
    284544
    284544</pre>
<pre>    569088
</pre> <p>Multiple field output with headers:</p> <pre><b># lfs df --output=source,avail /mnt/lustre</b>
UUID                   Available
lustre-MDT0000_UUID       112156
lustre-OST0000_UUID       284544
lustre-OST0001_UUID       284544</pre>
<pre>filesystem_summary:       569088
</pre> <p>Multiple field output without headers and filesystem summary:</p> <pre><b># lfs df --output=source,avail --no-header /mnt/lustre</b>
lustre-MDT0000_UUID       112156
lustre-OST0000_UUID       284544
lustre-OST0001_UUID       284544
</pre> <p>OST available space without headers (useful for finding minimum):</p> <pre><b># lfs df --output=avail --no-header -o /mnt/lustre</b>
     284544
     284544
</pre> <p>Single field for target OST1 (no headers, ideal for scripting):</p> <pre><b># lfs df --output=avail --ost=1 /mnt/lustre</b>
     284544
</pre> <p>Display only the filesystem summary:</p> <pre><b># lfs df --only-summary /mnt/lustre</b>
filesystem_summary:       626208        2800      569088   1%  /mnt/lustre
</pre> <h2>AVAILABILITY</h2>
<p><b>lfs df</b> is part of the <b>lustre</b>(7) filesystem package since release 1.4.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lustre</b>(7)</p>
