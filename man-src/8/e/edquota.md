---
title: "edquota(8)"
name: "edquota"
section: "8"
letter: "e"
url: "/docs/linux/man/8-edquota/"
description: "edquota – edit user quotas"
---

<p>edquota – edit user quotas</p> <h2>SYNOPSIS</h2>
<p>edquota [ -p protoname ] [ -u | -g | -P ] [ -rm ] [ -F format-name ] [ -f filesystem ] username | groupname | projectname...</p><p>edquota [ -u | -g | -P ] [ -F format-name ] [ -f filesystem ] -t</p><p>edquota [ -u | -g | -P ] [ -F format-name ] [ -f filesystem ] -T username | groupname | projectname...</p><h2>DESCRIPTION</h2>
<p><b>edquota</b> is a quota editor. One or more users, groups, or projects may be specified on the command line. If a number is given in the place of user/group/project name it is treated as an UID/GID/Project ID. For each user, group, or project a temporary file is created with an <small>ASCII</small> representation of the current disk quotas for that user, group, or project and an editor is then invoked on the file. The quotas may then be modified, new quotas added, etc. Setting a quota to zero indicates that no quota should be imposed.</p>
<p>Block usage and limits are reported and interpreted as multiples of kibibyte (1024 bytes) blocks by default. Symbols K, M, G, and T can be appended to numeric value to express kibibytes, mebibytes, gibibytes, and tebibytes.</p>
<p>Inode usage and limits are interpreted literally. Symbols k, m, g, and t can be appended to numeric value to express multiples of 10^3, 10^6, 10^9, and 10^12 inodes.</p>
<p>Users are permitted to exceed their soft limits for a grace period that may be specified per filesystem. Once the grace period has expired, the soft limit is enforced as a hard limit.</p>
<p>The current usage information in the file is for informational purposes; only the hard and soft limits can be changed.</p>
<p>Upon leaving the editor, <b>edquota</b> reads the temporary file and modifies the binary quota files to reflect the changes made.</p>
<p>The editor invoked is <b><a href="/docs/linux/man/1-editor/">editor</a></b>(1) unless either the <small><b>EDITOR</b></small> or the <small><b>VISUAL</b></small> environment variable specifies otherwise.</p>
<p>Only the super-user may edit quotas.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r, --remote</b></dt> 
<dd>Edit also non-local quota use rpc.rquotad on remote server to set quota. This option is available only if quota tools were compiled with enabled support for setting quotas over RPC. The <b>-n</b> option is equivalent, and is maintained for backward compatibility.</dd> 
<dt><b>-m, --no-mixed-pathnames</b></dt> 
<dd>Currently, pathnames of NFSv4 mountpoints are sent without leading slash in the path. <b>rpc.rquotad</b> uses this to recognize NFSv4 mounts and properly prepend pseudoroot of NFS filesystem to the path. If you specify this option, <b>edquota</b> will always send paths with a leading slash. This can be useful for legacy reasons but be aware that quota over RPC will stop working if you are using new <b>rpc.rquotad</b>.</dd> 
<dt><b>-u, --user</b></dt> 
<dd>Edit the user quota. This is the default.</dd> 
<dt><b>-g, --group</b></dt> 
<dd>Edit the group quota.</dd> 
<dt><b>-P, --project</b></dt> 
<dd>Edit the project quota.</dd> 
<dt><b>-p, --prototype=<i>protoname</i></b></dt> 
<dd>Duplicate the quotas of the prototypical user specified for each user specified. This is the normal mechanism used to initialize quotas for groups of users.</dd> 
<dt><b>--always-resolve</b></dt> 
<dd>Always try to translate user / group name to uid / gid even if the name is composed of digits only.</dd> 
<dt><b>-F, --format=<i>format-name</i></b></dt> 
<dd>Edit quota for specified format (ie. don't perform format autodetection). Possible format names are: <b>vfsold</b> Original quota format with 16-bit UIDs / GIDs, <b>vfsv0</b> Quota format with 32-bit UIDs / GIDs, 64-bit space usage, 32-bit inode usage and limits, <b>vfsv1</b> Quota format with 64-bit quota limits and usage, <b>rpc</b> (quota over NFS), <b>xfs</b> (quota on XFS filesystem)</dd> 
<dt><b>-f, --filesystem <i>filesystem</i></b></dt> 
<dd>Perform specified operations only for given filesystem (default is to perform operations for all filesystems with quota).</dd> 
<dt><b>-t, --edit-period</b></dt> 
<dd>Edit the soft time limits for each filesystem. In old quota format if the time limits are zero, the default time limits in <b>&lt;linux/quota.h&gt;</b> are used. In new quota format time limits must be specified (there is no default value set in kernel). Time units of 'seconds', 'minutes', 'hours', and 'days' are understood. Time limits are printed in the greatest possible time unit such that the value is greater than or equal to one.</dd> 
<dt><b>-T, --edit-times</b></dt> 
<dd>Edit time for the user/group/project when softlimit is enforced. Possible values are 'unset' or number and unit. Units are the same as in <b>-t</b> option.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>aquota.user</b> or <b>aquota.group</b></dt> 
<dd>quota file at the filesystem root (version 2 quota, non-XFS filesystems)</dd> 
<dt><b>quota.user</b> or <b>quota.group</b></dt> 
<dd>quota file at the filesystem root (version 1 quota, non-XFS filesystems)</dd> 
<dt><b>/etc/mtab</b></dt> 
<dd>mounted filesystems table</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-quota/">quota</a></b>(1), <b><a href="/docs/linux/man/1-editor/">editor</a></b>(1), <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/8-quotacheck/">quotacheck</a></b>(8), <b><a href="/docs/linux/man/8-quotaon/">quotaon</a></b>(8), <b><a href="/docs/linux/man/8-repquota/">repquota</a></b>(8), <b><a href="/docs/linux/man/8-setquota/">setquota</a></b>(8)</p>
