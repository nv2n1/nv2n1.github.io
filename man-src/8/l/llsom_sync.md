---
title: "llsom_sync(8)"
name: "llsom_sync"
section: "8"
letter: "l"
url: "/docs/linux/man/8-llsom_sync/"
description: "llsom_sync – Utility to sync file LSOM xattr."
---

<p>llsom_sync – Utility to sync file LSOM xattr.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>llsom_sync</code></td> <td>{<b>--mdt</b>|<b>-m</b>}<b>=</b><i>MDT</i> {<b>--user</b>|<b>-u</b>}<b>=</b><i>USER_ID</i> [<b>--daemonize</b>|<b>-d</b>] [<b>--verbose</b>|<b>-v</b>] [<b>--interval</b>|<b>-i</b>] [<b>--min-age</b>|<b>-a</b>] [<b>--max-cache</b>|<b>-c</b>] [<b>--sync</b>|<b>-s</b>] <i>LUSTRE_MOUNT_POINT</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>llsom_sync</b> is designed to sync file LSOM xattr in the Lustre Filesystem by using Lustre MDT changelogs. A changelog user must be registered (see lctl (8) changelog_register) before using this tool.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b>, <b>--mdt=</b><i>MDT</i></dt> 
<dd>The metadata device which need to be synced the LSOM xattr of files. A changelog user must be registered for this device.</dd> 
<dt><b>-u</b>, <b>--user=</b><i>USER_ID</i></dt> 
<dd>The changelog user id for the above MDT device. See lctl(8) changelog_register.</dd> 
<dt><b>--daemonize</b></dt> 
<dd>Daemonize the program. In daemon mode, the utility will scan, process the changelog records and sync the LSOM xattr for files periodically.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Produce a verbose output.</dd> 
<dt><b>--interval</b></dt> 
<dd>The time interval to scan the Lustre changelog and process the log record in daemon mode.</dd> 
<dt><b>--min-age</b></dt> 
<dd>The time that llsom_sync tool will not try to sync the SOM data for any files closed less than this many seconds old. The default min-age value is 600s (10 minutes).</dd> 
<dt><b>--max-cache</b></dt> 
<dd>The total memory used for the FID cache which can be with a suffix [KkGgMm]. The default max-cache value is 256MB. For the parameter value &lt; 100, it is taken as the percentage of total memory size used for the FID cache instead of the cache size.</dd> 
<dt><b>--sync</b></dt> 
<dd>Sync file data to make the dirty data out of cache to ensure the blocks count is correct when update the file LSOM xattr. This option could hurt server performance significantly if thousands of fsync requests are sent.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Register a changelog consumer for MDT lustre-MDT0000:</p> <pre><b># cl_user=$(ssh root@mds01 lctl --device lustre-MDT0000 changelog_register -n)</b>
<b># echo $cl_user</b>
cl1
</pre> <p>After perform some file operations on the Lustre Filesystem with mount point '/mnt/lustre' and the filesystem undergoes some changes, sync file LSOM xattr:</p> <pre><b># llsom_sync --mdt=lustre-MDT0000 --user=$cl_user --verbose /mnt/lustre</b>
</pre> <p>To deregister the changelog user (e.g. after this example, or if SOM updates are no longer needed):</p> <pre><b># ssh root@mds01 lctl --device lustre-MDT0000 changelog_deregister $cl_user</b>
</pre> <h2>AVAILABILITY</h2>
<p>The <b>llsom_sync</b> command is part of the <b>lustre</b>(7) filesystem package since release 2.12.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl</b>(8)</p>
