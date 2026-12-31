---

title: "quotasync(1)"
name: "quotasync"
section: "1"
letter: "q"
url: "/docs/linux/man/1-quotasync/"
description: "quotasync – synchronize in-kernel file system usage and limits to disk format"
---

<p>quotasync – synchronize in-kernel file system usage and limits to disk format</p> <h2>SYNOPSIS</h2>
<pre><code>quotasync [ -ugP ] mount-point...
quotasync [ -ugP ] -a
quotasync -h | -V</code></pre><h2>DESCRIPTION</h2>
<p><b>quotasync</b> flushes file system usage and limits from kernel memory to quota files stored in the file system. By default only the user quotas are synchronized.</p>
<p>This tool can be useful if you want to display accurate quotas by tools that parse quota files, like <b><a href="/docs/linux/man/8-repquota/">repquota</a></b>(8).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --user</b></dt> 
<dd>Synchronize user usage and limits.</dd> 
<dt><b>-g, --group</b></dt> 
<dd>Synchronize group usage and limits.</dd> 
<dt><b>-P, --project</b></dt> 
<dd>Synchronize project usage and limits.</dd> 
<dt><b>-a, --all</b></dt> 
<dd>Synchronize usage and limits on all file systems. You have to specify this option or to specify desired file systems.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show program version information and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show program usage and exit.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>If requested synchronization fails, or invalid option is given, <b>quotasync</b> will terminate with non-zero exit code. Otherwise it will return zero.</p> <h2>FILES</h2>
<dl> 
<dt><b>aquota.user or aquota.group</b></dt> 
<dd>Quota file at the file system root (version 2 quota, non-XFS/GFS2 file systems).</dd> 
<dt><b>quota.user or quota.group</b></dt> 
<dd>Quota file at the file system root (version 1 quota, non-XFS/GFS2 file systems).</dd> 
<dt><b>/etc/mtab</b></dt> 
<dd>List of mounted file systems maintained by user space.</dd> 
<dt><b>/proc/mounts</b></dt> 
<dd>List of mounted file systems maintained by kernel.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-quota/">quota</a></b>(1), <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b><a href="/docs/linux/man/8-quotacheck/">quotacheck</a></b>(8), <b><a href="/docs/linux/man/8-quotaon/">quotaon</a></b>(8), <b><a href="/docs/linux/man/8-repquota/">repquota</a></b>(8), <b><a href="/docs/linux/man/8-warnquota/">warnquota</a></b>(8).</p>
