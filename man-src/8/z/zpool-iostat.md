---
title: "zpool-iostat(8)"
name: "zpool-iostat"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-iostat/"
description: "zpool-iostat – display logical I/O statistics for ZFS storage pools"
---

<p><code>zpool-iostat</code> – display logical I/O statistics for ZFS storage pools</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>iostat</code> [[[<code>-c</code> <var>SCRIPT</var>] [<code>-lq</code>]]|<code>-rw</code>] [<code>-T</code> <b>u</b>|<b>d</b>] [<code>-ghHLnpPvy</code>] [<var>pool</var>…|[<var>pool vdev</var>…]|<var>vdev</var>…] [<var>interval</var> [<var>count</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Displays logical I/O statistics for the given pools/vdevs. Physical I/O statistics may be observed via <a href="/docs/linux/man/1-iostat/">iostat</a>(1). If writes are located nearby, they may be merged into a single larger operation. Additional I/O may be generated depending on the level of vdev redundancy. To filter output, you may pass in a list of pools, a pool and list of vdevs in that pool, or a list of any vdevs from any pool. If no items are specified, statistics for every pool in the system are shown. When given an <var>interval</var>, the statistics are printed every <var>interval</var> seconds until killed. If <code>-n</code> flag is specified the headers are displayed only once, otherwise they are displayed periodically. If <var>count</var> is specified, the command exits after <var>count</var> reports are printed. The first report printed is always the statistics since boot regardless of whether <var>interval</var> and <var>count</var> are passed. However, this behavior can be suppressed with the <code>-y</code> flag. Also note that the units of <b>K</b>, <b>M</b>, <b>G</b>… that are printed in the report are in base 1024. To get the raw values, use the <code>-p</code> flag.</p>
<dl> 
<dt><code>-c</code> [<var>SCRIPT1</var>[,<var>SCRIPT2</var>]…]</dt> 
<dd>Run a script (or scripts) on each vdev and include the output as a new column in the <code>zpool</code> <code>iostat</code> output. Users can run any script found in their ~/.zpool.d directory or from the system /etc/zfs/zpool.d directory. Script names containing the slash (<b>/</b>) character are not allowed. The default search path can be overridden by setting the <b>ZPOOL_SCRIPTS_PATH</b> environment variable. A privileged user can only run <code>-c</code> if they have the <b>ZPOOL_SCRIPTS_AS_ROOT</b> environment variable set. If a script requires the use of a privileged command, like <a href="/docs/linux/man/8-smartctl/">smartctl</a>(8), then it's recommended you allow the user access to it in /etc/sudoers. <p>If <code>-c</code> is passed without a script name, it prints a list of all scripts. <code>-c</code> also sets verbose mode (<code>-v</code>).</p> <p>Script output should be in the form of &quot;name=value&quot;. The column name is set to &quot;name&quot; and the value is set to &quot;value&quot;. Multiple lines can be used to output multiple columns. The first line of output not in the &quot;name=value&quot; format is displayed without a column title, and no more output after that is displayed. This can be useful for printing error messages. Blank or NULL values are printed as a '-' to make output AWKable.</p> <p>The following environment variables are set before running each script:</p> <dl> 
<dt><b>VDEV_PATH</b></dt> 
<dd>Full path to the vdev</dd> 
<dt><b>VDEV_UPATH</b></dt> 
<dd>Underlying path to the vdev (/dev/sd*). For use with device mapper, multipath, or partitioned vdevs.</dd> 
<dt><b>VDEV_ENC_SYSFS_PATH</b></dt> 
<dd>The sysfs path to the enclosure for the vdev (if any).</dd> </dl> </dd> 
<dt><code>-T</code> <b>u</b>|<b>d</b></dt> 
<dd>Display a time stamp. Specify <b>u</b> for a printed representation of the internal representation of time. See <a href="/docs/linux/man/1-time/">time</a>(1). Specify <b>d</b> for standard date format. See <a href="/docs/linux/man/1-date/">date</a>(1).</dd> 
<dt><code>-g</code></dt> 
<dd>Display vdev GUIDs instead of the normal device names. These GUIDs can be used in place of device names for the zpool detach/offline/remove/replace commands.</dd> 
<dt><code>-H</code></dt> 
<dd>Scripted mode. Do not display headers, and separate fields by a single tab instead of arbitrary space.</dd> 
<dt><code>-L</code></dt> 
<dd>Display real paths for vdevs resolving all symbolic links. This can be used to look up the current block device name regardless of the /dev/disk/ path used to open it.</dd> 
<dt><code>-n</code></dt> 
<dd>Print headers only once when passed</dd> 
<dt><code>-p</code></dt> 
<dd>Display numbers in parsable (exact) values. Time values are in nanoseconds.</dd> 
<dt><code>-P</code></dt> 
<dd>Display full paths for vdevs instead of only the last component of the path. This can be used in conjunction with the <code>-L</code> flag.</dd> 
<dt><code>-r</code></dt> 
<dd>Print request size histograms for the leaf vdev's I/O. This includes histograms of individual I/O (ind) and aggregate I/O (agg). These stats can be useful for observing how well I/O aggregation is working. Note that TRIM I/O may exceed 16M, but will be counted as 16M.</dd> 
<dt><code>-v</code></dt> 
<dd>Verbose statistics Reports usage statistics for individual vdevs within the pool, in addition to the pool-wide statistics.</dd> 
<dt><code>-y</code></dt> 
<dd>Normally the first line of output reports the statistics since boot: suppress it.</dd> 
<dt><code>-w</code></dt> 
<dd>Display latency histograms: <dl> 
<dt><b>total_wait</b></dt> 
<dd>Total I/O time (queuing + disk I/O time).</dd> 
<dt><b>disk_wait</b></dt> 
<dd>Disk I/O time (time reading/writing the disk).</dd> 
<dt><b>syncq_wait</b></dt> 
<dd>Amount of time I/O spent in synchronous priority queues. Does not include disk time.</dd> 
<dt><b>asyncq_wait</b></dt> 
<dd>Amount of time I/O spent in asynchronous priority queues. Does not include disk time.</dd> 
<dt><b>scrub</b></dt> 
<dd>Amount of time I/O spent in scrub queue. Does not include disk time.</dd> 
<dt><b>rebuild</b></dt> 
<dd>Amount of time I/O spent in rebuild queue. Does not include disk time.</dd> </dl> </dd> 
<dt><code>-l</code></dt> 
<dd>Include average latency statistics: <dl> 
<dt><b>total_wait</b></dt> 
<dd>Average total I/O time (queuing + disk I/O time).</dd> 
<dt><b>disk_wait</b></dt> 
<dd>Average disk I/O time (time reading/writing the disk).</dd> 
<dt><b>syncq_wait</b></dt> 
<dd>Average amount of time I/O spent in synchronous priority queues. Does not include disk time.</dd> 
<dt><b>asyncq_wait</b></dt> 
<dd>Average amount of time I/O spent in asynchronous priority queues. Does not include disk time.</dd> 
<dt><b>scrub</b></dt> 
<dd>Average queuing time in scrub queue. Does not include disk time.</dd> 
<dt><b>trim</b></dt> 
<dd>Average queuing time in trim queue. Does not include disk time.</dd> 
<dt><b>rebuild</b></dt> 
<dd>Average queuing time in rebuild queue. Does not include disk time.</dd> </dl> </dd> 
<dt><code>-q</code></dt> 
<dd>Include active queue statistics. Each priority queue has both pending (<b>pend</b>) and active (<b>activ</b>) I/O requests. Pending requests are waiting to be issued to the disk, and active requests have been issued to disk and are waiting for completion. These stats are broken out by priority queue: <dl> 
<dt><b>syncq_read/write</b></dt> 
<dd>Current number of entries in synchronous priority queues.</dd> 
<dt><b>asyncq_read/write</b></dt> 
<dd>Current number of entries in asynchronous priority queues.</dd> 
<dt><b>scrubq_read</b></dt> 
<dd>Current number of entries in scrub queue.</dd> 
<dt><b>trimq_write</b></dt> 
<dd>Current number of entries in trim queue.</dd> 
<dt><b>rebuildq_write</b></dt> 
<dd>Current number of entries in rebuild queue.</dd> </dl> <p>All queue statistics are instantaneous measurements of the number of entries in the queues. If you specify an interval, the measurements will be sampled from the end of the interval.</p> </dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 13: Adding Cache Devices to a ZFS Pool</h3>
<p>The following command adds two disks for use as cache devices to a ZFS storage pool:</p>
<p><code># <code>zpool</code> <code>add</code> <var>pool</var> <b>cache</b> sdc sdd</code></p>
<p>Once added, the cache devices gradually fill with content from main memory. Depending on the size of your cache devices, it could take over an hour for them to fill. Capacity and reads can be monitored using the <code>iostat</code> subcommand as follows:</p>
<p><code># <code>zpool</code> <code>iostat</code> <code>-v</code> <var>pool 5</var></code></p> <h3>Example 16: Adding output columns</h3>
<p>Additional columns can be added to the <code>zpool</code> <code>status</code> and <code>zpool</code> <code>iostat</code> output with <code>-c</code>.</p> <pre># <code>zpool</code> <code>status</code> <code>-c</code> vendor,model,size
   NAME     STATE  READ WRITE CKSUM vendor  model        size
   tank     ONLINE 0    0     0
   mirror-0 ONLINE 0    0     0
   U1       ONLINE 0    0     0     SEAGATE ST8000NM0075 7.3T
   U10      ONLINE 0    0     0     SEAGATE ST8000NM0075 7.3T
   U11      ONLINE 0    0     0     SEAGATE ST8000NM0075 7.3T
   U12      ONLINE 0    0     0     SEAGATE ST8000NM0075 7.3T
   U13      ONLINE 0    0     0     SEAGATE ST8000NM0075 7.3T
   U14      ONLINE 0    0     0     SEAGATE ST8000NM0075 7.3T

# <code>zpool</code> <code>iostat</code> <code>-vc</code> size
              capacity     operations     bandwidth
pool        alloc   free   read  write   read  write  size
----------  -----  -----  -----  -----  -----  -----  ----
rpool       14.6G  54.9G      4     55   250K  2.69M
  sda1      14.6G  54.9G      4     55   250K  2.69M   70G
----------  -----  -----  -----  -----  -----  -----  ----</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-iostat/">iostat</a>(1), <a href="/docs/linux/man/8-smartctl/">smartctl</a>(8), zpool-list(8), zpool-status(8)</p>
