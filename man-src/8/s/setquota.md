---
title: "setquota(8)"
name: "setquota"
section: "8"
letter: "s"
url: "/docs/linux/man/8-setquota/"
description: "setquota – set disk quotas"
---

<p>setquota – set disk quotas</p> <h2>SYNOPSIS</h2>
<p>setquota [ -rm ] [ -u | -g | -P ] [ -F quotaformat ] name block-softlimit block-hardlimit inode-softlimit inode-hardlimit -a | filesystem...</p><p>setquota [ -rm ] [ -u | -g | -P ] [ -F quotaformat ] [ -p protoname ] name -a | filesystem...</p><p>setquota -b [ -rm ] [ -u | -g | -P ] [ -F quotaformat ] -a | filesystem...</p><p>setquota -t [ -u | -g | -P ] [ -F quotaformat ] block-grace inode-grace -a | filesystem...</p><p>setquota -T [ -u | -g | -P ] [ -F quotaformat ] name block-grace inode-grace -a | filesystem...</p><h2>DESCRIPTION</h2>
<p><b>setquota</b> is a command line quota editor. The filesystem, user/group/project name and new quotas for this filesystem can be specified on the command line. Note that if a number is given in the place of a user/group/project name it is treated as an UID/GID/project ID.</p>
<dl> 
<dt><b>-r, --remote</b></dt> 
<dd>Edit also remote quota use rpc.rquotad on remote server to set quota. This option is available only if quota tools were compiled with enabled support for setting quotas over RPC.</dd> 
<dt><b>-m, --no-mixed-pathnames</b></dt> 
<dd>Currently, pathnames of NFSv4 mountpoints are sent without leading slash in the path. <b>rpc.rquotad</b> uses this to recognize NFSv4 mounts and properly prepend pseudoroot of NFS filesystem to the path. If you specify this option, <b>setquota</b> will always send paths with a leading slash. This can be useful for legacy reasons but be aware that quota over RPC will stop working if you are using new <b>rpc.rquotad</b>.</dd> 
<dt><b>-F, --format=<i>quotaformat</i></b></dt> 
<dd>Perform setting for specified format (ie. don't perform format autodetection). Possible format names are: <b>vfsold</b> Original quota format with 16-bit UIDs / GIDs, <b>vfsv0</b> Quota format with 32-bit UIDs / GIDs, 64-bit space usage, 32-bit inode usage and limits, <b>vfsv1</b> Quota format with 64-bit quota limits and usage, <b>rpc</b> (quota over NFS), <b>xfs</b> (quota on XFS filesystem)</dd> 
<dt><b>-u, --user</b></dt> 
<dd>Set user quotas for named user. This is the default.</dd> 
<dt><b>-g, --group</b></dt> 
<dd>Set group quotas for named group.</dd> 
<dt><b>-P, --project</b></dt> 
<dd>Set project quotas for named project.</dd> 
<dt><b>-p, --prototype=<i>protoname</i></b></dt> 
<dd>Use quota settings of user, group or project <i>protoname</i> to set the quota for the named user, group or project.</dd> 
<dt><b>--always-resolve</b></dt> 
<dd>Always try to translate user / group / project name to uid / gid / project ID even if the name is composed of digits only.</dd> 
<dt><b>-b, --batch</b></dt> 
<dd>Read information to set from stdin (input format is <i>name block-softlimit block-hardlimit inode-softlimit inode-hardlimit</i> ). Empty lines and lines starting with # are ignored.</dd> 
<dt><b>-c, --continue-batch</b></dt> 
<dd>If parsing of an input line in batch mode fails, continue with processing the next line.</dd> 
<dt><b>-t, --edit-period</b></dt> 
<dd>Set grace times for users/groups/projects. Times <b>block-grace</b> and <b>inode-grace</b> are specified in seconds.</dd> 
<dt><b>-T, --edit-times</b></dt> 
<dd>Alter times for individual user/group/project when softlimit is enforced. Times <b>block-grace</b> and <b>inode-grace</b> are specified in seconds or can be string 'unset'.</dd> 
<dt><b>-a, --all</b></dt> 
<dd>Go through all filesystems with quota in <b>/etc/mtab</b> and perform setting.</dd>
</dl>
<p><i>block-softlimit</i> and <i>block-hardlimit</i> are interpreted as multiples of kibibyte (1024 bytes) blocks by default. Symbols K, M, G, and T can be appended to numeric value to express kibibytes, mebibytes, gibibytes, and tebibytes.</p>
<p><i>inode-softlimit</i> and <i>inode-hardlimit</i> are interpreted literally. Symbols k, m, g, and t can be appended to numeric value to express multiples of 10^3, 10^6, 10^9, and 10^12 inodes.</p>
<p>To disable a quota, set the corresponding parameter to 0. To change quotas for several filesystems, invoke once for each filesystem.</p>
<p>Only the super-user may edit quotas.</p> <h2>FILES</h2>
<dl> 
<dt><b>aquota.user or aquota.group</b></dt> 
<dd>quota file at the filesystem root (version 2 quota, non-XFS filesystems)</dd> 
<dt><b>quota.user or quota.group</b></dt> 
<dd>quota file at the filesystem root (version 1 quota, non-XFS filesystems)</dd> 
<dt><b>/etc/mtab</b></dt> 
<dd>mounted filesystem table</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-edquota/">edquota</a></b>(8), <b><a href="/docs/linux/man/1-quota/">quota</a></b>(1), <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/8-quotacheck/">quotacheck</a></b>(8), <b><a href="/docs/linux/man/8-quotaon/">quotaon</a></b>(8), <b><a href="/docs/linux/man/8-repquota/">repquota</a></b>(8)</p>
