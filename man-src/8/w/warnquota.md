---
title: "warnquota(8)"
name: "warnquota"
section: "8"
letter: "w"
url: "/docs/linux/man/8-warnquota/"
description: "warnquota – send mail to users over quota"
---

<p>warnquota – send mail to users over quota</p> <h2>SYNOPSIS</h2>
<pre><code>warnquota [ -ugsid ] [ -F quotaformat ] [ -q quotatab ] [ -c configfile ] [ -a adminsfile ] [ filesystem... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>warnquota</b> checks the disk quota for specified local filesystems (or for each local filesystem if none specified) and mails a warning message to those users who have reached their softlimit. It is typically run via <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8).</p>
<dl> 
<dt><b>-F, --format=<i>quotaformat</i></b></dt> 
<dd>Perform setting for specified format (ie. don't perform format autodetection). Possible format names are: <b>vfsold</b> Original quota format with 16-bit UIDs / GIDs, <b>vfsv0</b> Quota format with 32-bit UIDs / GIDs, 64-bit space usage, 32-bit inode usage and limits, <b>vfsv1</b> Quota format with 64-bit quota limits and usage, <b>xfs</b> Quota on XFS filesystem.</dd> 
<dt><b>-q, --quota-tab=<i>quotatab</i></b></dt> 
<dd>Use <i>quotatab</i> instead of <i>/etc/quotatab</i> as file with device description strings (see <b><a href="/docs/linux/man/5-quotatab/">quotatab</a></b>(5) for syntax).</dd> 
<dt><b>-c, --config=<i>configfile</i></b></dt> 
<dd>Use <i>configfile</i> instead of <i>/etc/warnquota.conf</i> as configuration file (see <b><a href="/docs/linux/man/5-warnquota-conf/">warnquota.conf</a></b>(5) for syntax).</dd> 
<dt><b>-a, --admins-file=<i>adminsfile</i></b></dt> 
<dd>Use <i>adminsfile</i> instead of <i>/etc/quotagrpadmins</i> as a file with administrators of the groups (see <b><a href="/docs/linux/man/5-quotagrpadmins/">quotagrpadmins</a></b>(5) for syntax).</dd> 
<dt><b>-u, --user</b></dt> 
<dd>check whether users are not exceeding quotas (default).</dd> 
<dt><b>-g, --group</b></dt> 
<dd>check whether groups are not exceeding quotas. If group is exceeding quota a mail is sent to the user specified in /etc/quotagrpadmins.</dd> 
<dt><b>-s, --human-readable[=<i>units</i>]</b></dt> 
<dd>Try to report used space, number of used inodes and limits in more appropriate units than the default ones. Units can be also specified explicitely by an optional argument in format [ <b>kgt</b> ],[ <b>kgt</b> ] where the first character specifies space units and the second character specifies inode units.</dd> 
<dt><b>-i, --no-autofs</b></dt> 
<dd>ignore mountpoints mounted by automounter.</dd> 
<dt><b>-d, --no-details</b></dt> 
<dd>do not attach quota report in email.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>aquota.user</b></dt> 
<dd>quota file at the filesystem root (version 2 quota, non-XFS filesystems)</dd> 
<dt><b>quota.user</b></dt> 
<dd>quota file at the filesystem root (version 1 quota, non-XFS filesystems)</dd> 
<dt><b>/etc/warnquota.conf</b></dt> 
<dd>configuration file</dd> 
<dt><b>/etc/quotatab</b></dt> 
<dd>device description</dd> 
<dt><b>/etc/quotagrpadmins</b></dt> 
<dd>administrators of the groups</dd> 
<dt><b>/etc/mtab</b></dt> 
<dd>default filesystems</dd> 
<dt><b>/etc/passwd</b></dt> 
<dd>default set of users</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-quota/">quota</a></b>(1), <b><a href="/docs/linux/man/5-quotatab/">quotatab</a></b>(5), <b><a href="/docs/linux/man/5-quotagrpadmins/">quotagrpadmins</a></b>(5), <b><a href="/docs/linux/man/5-warnquota-conf/">warnquota.conf</a></b>(5), <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8), <b><a href="/docs/linux/man/8-edquota/">edquota</a></b>(8).</p> <h2>AUTHORS</h2>
<p><b><a href="/docs/linux/man/8-warnquota/">warnquota</a></b>(8) was written by Marco van Wieringen &lt;mvw@planets.elm.net&gt;, modifications by Jan Kara &lt;jack@suse.cz&gt;. This reference page written by Heiko Schlittermann &lt;heiko@lotte.sax.de&gt;, modifications by Jan Kara</p>
