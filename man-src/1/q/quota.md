---

title: "quota(1)"
name: "quota"
section: "1"
letter: "q"
url: "/docs/linux/man/1-quota/"
description: "quota – display disk usage and limits"
---

<p>quota – display disk usage and limits</p> <h2>SYNOPSIS</h2>
<pre><code>quota [ -F format-name ] [ -guqvswi ] [ -l | [ -QAm ]]
quota [ -F format-name ] [ -qvswi ] [ -l | [ -QAm ]] -u user...
quota [ -F format-name ] [ -qvswi ] [ -l | [ -QAm ]] -g group...
quota [ -F format-name ] [ -qvswi ] [ -l | [ -QAm ]] -P project...
quota [ -F format-name ] [ -qvswugQm ] -f filesystem...</code></pre><h2>DESCRIPTION</h2>
<p><b>quota</b> displays users' disk usage and limits. By default only the user quotas are printed. By default space usage and limits are shown in kbytes (and are named blocks for historical reasons).</p>
<p><b>quota</b> reports the quotas of all the filesystems listed in <b>/etc/mtab</b>. For filesystems that are NFS-mounted a call to the rpc.rquotad on the server machine is performed to get the information.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-F, --format=<i>format-name</i></b></dt> 
<dd>Show quota for specified format (ie. don't perform format autodetection). Possible format names are: <b>vfsold</b> Original quota format with 16-bit UIDs / GIDs, <b>vfsv0</b> Quota format with 32-bit UIDs / GIDs, 64-bit space usage, 32-bit inode usage and limits, <b>vfsv1</b> Quota format with 64-bit quota limits and usage, <b>rpc</b> (quota over NFS), <b>xfs</b> (quota on XFS filesystem)</dd> 
<dt><b>-g, --group</b></dt> 
<dd>Print group quotas for the group of which the user is a member. The optional <b>group</b> argument(s) restricts the display to the specified group(s).</dd> 
<dt><b>-u, --user</b></dt> 
<dd>flag is equivalent to the default.</dd> 
<dt><b>-P, --project</b></dt> 
<dd>Print project quotas for the specified project.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>will display quotas on filesystems where no storage is allocated.</dd> 
<dt><b>-s, --human-readable[=<i>units</i>]</b></dt> 
<dd>option will make <b><a href="/docs/linux/man/1-quota/">quota</a></b>(1) try to choose units for showing limits, used space and used inodes. Units can be also specified explicitely by an optional argument in format [ <b>kgt</b> ],[ <b>kgt</b> ] where the first character specifies space units and the second character specifies inode units.</dd> 
<dt><b>--always-resolve</b></dt> 
<dd>Always try to translate user / group name to uid / gid even if the name is composed of digits only.</dd> 
<dt><b>-p, --raw-grace</b></dt> 
<dd>When user is in grace period, report time in seconds since epoch when his grace time runs out (or has run out). Field is '0' when no grace time is in effect. This is especially useful when parsing output by a script.</dd> 
<dt><b>-i, --no-autofs</b></dt> 
<dd>ignore mountpoints mounted by automounter</dd> 
<dt><b>-l, --local-only</b></dt> 
<dd>report quotas only on local filesystems (ie. ignore NFS mounted filesystems).</dd> 
<dt><b>-A, --all-nfs</b></dt> 
<dd>report quotas for all NFS filesystems even if they report to be on the same device.</dd> 
<dt><b>-f, --filesystem-list</b></dt> 
<dd>report quotas only for filesystems specified on command line.</dd> 
<dt><b>--filesystem=<i>path</i></b></dt> 
<dd>report quotas only for filesystem <b>path</b>. This option can be specified multiple types and quota will be reported for each specified filesystem. Unlike command line option <b>-f</b> remaining command like arguments are still treated as user / group / project names to report.</dd> 
<dt><b>-m, --no-mixed-pathnames</b></dt> 
<dd>Currently, pathnames of NFSv4 mountpoints are sent without leading slash in the path. <b>rpc.rquotad</b> uses this to recognize NFSv4 mounts and properly prepend pseudoroot of NFS filesystem to the path. If you specify this option, <b>quota</b> will always send paths with a leading slash. This can be useful for legacy reasons but be aware that quota over RPC will stop working if you are using new <b>rpc.rquotad</b>.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Print a more terse message, containing only information on filesystems where usage is over quota.</dd> 
<dt><b>-Q, --quiet-refuse</b></dt> 
<dd>Do not print error message if connection to <b>rpc.rquotad</b> is refused (usually this happens when <b>rpc.rquotad</b> is not running on the server).</dd> 
<dt><b>-w, --no-wrap</b></dt> 
<dd>Do not wrap the line if the device name is too long. This can be useful when parsing the output of <b><a href="/docs/linux/man/1-quota/">quota</a></b>(1) by a script.</dd> 
<dt><b>--show-mntpoint</b></dt> 
<dd>Show also mount point as a filesystem identification.</dd> 
<dt><b>--hide-device</b></dt> 
<dd>Do not show device name in a filesystem identification.</dd>
</dl>
<p>Specifying both <b>-g</b> and <b>-u</b> displays both the user quotas and the group quotas (for the user).</p>
<p>Only the super-user may use the <b>-u</b> flag and the optional <b>user</b> argument to view the limits of other users. Also viewing of project quota usage and limits is limited to super-user only. Non-super-users can use the <b>-g</b> flag and optional <b>group</b> argument to view only the limits of groups of which they are members.</p>
<p>The <b>-q</b> flag takes precedence over the <b>-v</b> flag.</p> <h2>DIAGNOSTICS</h2>
<p>If <b>quota</b> exits with a non-zero status, one or more filesystems are over quota.</p> <h2>FILES</h2>
<dl> 
<dt><b>aquota.user or aquota.group</b></dt> 
<dd>quota file at the filesystem root (version 2 quota, non-XFS filesystems)</dd> 
<dt><b>quota.user or quota.group</b></dt> 
<dd>quota file at the filesystem root (version 1 quota, non-XFS filesystems)</dd> 
<dt><b>/etc/mtab</b></dt> 
<dd>default filesystems</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5), <b><a href="/docs/linux/man/8-edquota/">edquota</a></b>(8), <b><a href="/docs/linux/man/8-quotacheck/">quotacheck</a></b>(8), <b><a href="/docs/linux/man/8-quotaon/">quotaon</a></b>(8), <b><a href="/docs/linux/man/8-quota_nld/">quota_nld</a></b>(8), <b><a href="/docs/linux/man/8-repquota/">repquota</a></b>(8), <b><a href="/docs/linux/man/8-warnquota/">warnquota</a></b>(8), <b><a href="/docs/linux/man/8-setquota/">setquota</a></b>(8)</p>
