---
title: "quotacheck(8)"
name: "quotacheck"
section: "8"
letter: "q"
url: "/docs/linux/man/8-quotacheck/"
description: "quotacheck – scan a filesystem for disk usage, create, check and repair quota files"
---

<p>quotacheck – scan a filesystem for disk usage, create, check and repair quota files</p> <h2>SYNOPSIS</h2>
<pre><code>quotacheck [ -gubcfinvdMmR ] [ -F quota-format ] -a | filesystem</code></pre><h2>DESCRIPTION</h2>
<p><b>quotacheck</b> examines each filesystem, builds a table of current disk usage, and compares this table against that recorded in the disk quota file for the filesystem (this step is omitted if option <b>-c</b> is specified). If any inconsistencies are detected, both the quota file and the current system copy of the incorrect quotas are updated (the latter only occurs if an active filesystem is checked which is not advised). By default, only user quotas are checked. <b>quotacheck</b> expects each filesystem to be checked to have quota files named <i>[a]quota.user</i> and <i>[a]quota.group</i> located at the root of the associated filesystem. If a file is not present, <b>quotacheck</b> will create it.</p>
<p>If the quota file is corrupted, <b>quotacheck</b> tries to save as much data as possible. Rescuing data may need user intervention. With no additional options <b>quotacheck</b> will simply exit in such a situation. When in interactive mode (option <b>-i</b>) , the user is asked for advice. Advice can also be provided from command line (see option <b>-n</b>) , which is useful when <b>quotacheck</b> is run automatically (ie. from script) and failure is unacceptable.</p>
<p><b>quotacheck</b> should be run each time the system boots and mounts non-valid filesystems. This is most likely to happen after a system crash.</p>
<p>It is strongly recommended to run <b>quotacheck</b> with quotas turned off for the filesystem. Otherwise, possible damage or loss to data in the quota files can result. It is also unwise to run <b>quotacheck</b> on a live filesystem as actual usage may change during the scan. To prevent this, <b>quotacheck</b> tries to remount the filesystem read-only before starting the scan. After the scan is done it remounts the filesystem read-write. You can disable this with option <b>-m</b>. You can also make <b>quotacheck</b> ignore the failure to remount the filesystem read-only with option <b>-M</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b, --backup</b></dt> 
<dd>Forces <b>quotacheck</b> to make backups of the quota file before writing the new data.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd><b>quotacheck</b> reports its operation as it progresses. Normally it operates silently. If the option is specified twice, also the current directory is printed (note that printing can slow down the scan measurably).</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Enable debugging mode. It will result in a lot of information which can be used in debugging the program. The output is very verbose and the scan will be slow.</dd> 
<dt><b>-u, --user</b></dt> 
<dd>Only user quotas listed in <i>/etc/mtab</i> or on the filesystems specified are to be checked. This is the default action.</dd> 
<dt><b>-g, --group</b></dt> 
<dd>Only group quotas listed in <i>/etc/mtab</i> or on the filesystems specified are to be checked.</dd> 
<dt><b>-c, --create-files</b></dt> 
<dd>Don't read existing quota files. Just perform a new scan and save it to disk. <b>quotacheck</b> also skips scanning of old quota files when they are not found.</dd> 
<dt><b>-f, --force</b></dt> 
<dd>Forces checking and writing of new quota files on filesystems with quotas enabled. This is not recommended as the created quota files may be out of sync.</dd> 
<dt><b>-M, --try-remount</b></dt> 
<dd>This flag forces checking of filesystem in read-write mode if a remount fails. Do this only when you are sure no process will write to a filesystem while scanning.</dd> 
<dt><b>-m, --no-remount</b></dt> 
<dd>Don't try to remount filesystem read-only. See comment with option <b>-M</b>.</dd> 
<dt><b>-i, --interactive</b></dt> 
<dd>Interactive mode. By default <b>quotacheck</b> exits when it finds an error. In interactive mode user is asked for input instead. See option <b>-n</b>.</dd> 
<dt><b>-n, --use-first-dquot</b></dt> 
<dd>If the quota files become corrupted, it is possible for duplicate entries for a single user or group ID to exist. Normally in this case, <b>quotacheck</b> exits or asks user for input. When this option is set, the first entry found is always used (this option works in interactive mode too).</dd> 
<dt><b>-F, --format=<i>format-name</i></b></dt> 
<dd>Check and fix quota files of specified format (ie. don't perform format auto-detection). This is recommended as detection might not work well on corrupted quota files. Possible format names are: <b>vfsold</b> Original quota format with 16-bit UIDs / GIDs, <b>vfsv0</b> Quota format with 32-bit UIDs / GIDs, 64-bit space usage, 32-bit inode usage and limits, <b>vfsv1</b> Quota format with 64-bit quota limits and usage, <b>rpc</b> (quota over NFS), <b>xfs</b> (quota on XFS filesystem)</dd> 
<dt><b>-a, --all</b></dt> 
<dd>Check all mounted non-NFS filesystems in <b>/etc/mtab</b></dd> 
<dt><b>-R, --exclude-root</b></dt> 
<dd>When used together with the <b>-a</b> option, all filesystems except for the root filesystem are checked for quotas.  </dd>
</dl> <h2>NOTE</h2>
<p><b>quotacheck</b> should only be run by super-user. Non-privileged users are presumably not allowed to read all the directories on the given filesystem.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-quota/">quota</a></b>(1), <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5), <b><a href="/docs/linux/man/8-quotaon/">quotaon</a></b>(8), <b><a href="/docs/linux/man/8-repquota/">repquota</a></b>(8), <b><a href="/docs/linux/man/8-convertquota/">convertquota</a></b>(8), <b><a href="/docs/linux/man/8-setquota/">setquota</a></b>(8), <b><a href="/docs/linux/man/8-edquota/">edquota</a></b>(8), <b><a href="/docs/linux/man/8-fsck/">fsck</a></b>(8), <b>efsck</b>(8), <b><a href="/docs/linux/man/8-e2fsck/">e2fsck</a></b>(8), <b>xfsck</b>(8)</p>
 <h2>FILES</h2>
<dl> 
<dt><b>aquota.user or aquota.group</b></dt> 
<dd>located at filesystem root with quotas (version 2 quota, non-XFS filesystems)</dd> 
<dt><b>quota.user or quota.group</b></dt> 
<dd>located at filesystem root with quotas (version 1 quota, non-XFS filesystems)</dd> 
<dt><b>/etc/mtab</b></dt> 
<dd>names and locations of mounted filesystems</dd>
</dl> <h2>AUTHOR</h2>
<p>Jan Kara &lt;jack@suse.cz&gt; <br/> Based on old <b>quotacheck</b> by: <br/> Edvard Tuinder &lt;ed@elm.net&gt; <br/> Marco van Wieringen &lt;mvw@planets.elm.net&gt;</p>
