---
title: "quotaoff(8)"
name: "quotaoff"
section: "8"
letter: "q"
url: "/docs/linux/man/8-quotaoff/"
description: "quotaon, quotaoff – turn filesystem quotas on and off"
---

<p>quotaon, quotaoff – turn filesystem quotas on and off</p> <h2>SYNOPSIS</h2>
<p>quotaon [ -vugfp ] [ -F format-name ] filesystem... quotaon [ -avugPfp ] [ -F format-name ]</p><p>quotaoff [ -vugPp ] [ -x state ] filesystem... quotaoff [ -avugp ]</p><h2>DESCRIPTION</h2> <h3>quotaon</h3>
<p><b>quotaon</b> announces to the system that disk quotas should be enabled on one or more filesystems. The filesystem quota files must be present in the root directory of the specified filesystem and be named either <i>aquota.user</i> (for version 2 user quota), <i>quota.user</i> (for version 1 user quota), <i>aquota.group</i> (for version 2 group quota), or <i>quota.group</i> (for version 1 group quota).</p>
<p>XFS filesystems are a special case - XFS considers quota information as filesystem metadata and uses journaling to provide a higher level guarantee of consistency. There are two components to the XFS disk quota system: accounting and limit enforcement. XFS filesystems require that quota accounting be turned on at mount time. It is possible to enable and disable limit enforcement on an XFS filesystem after quota accounting is already turned on. The default is to turn on both accounting and enforcement.</p>
<p>The XFS quota implementation does not maintain quota information in user-visible files, but rather stores this information internally.</p> <h3>quotaoff</h3>
<p><b>quotaoff</b> announces to the system that the specified filesystems should have any disk quotas turned off.</p> <h2>OPTIONS</h2> <h3>quotaon</h3>
<dl> 
<dt><b>-F, --format=<i>format-name</i></b></dt> 
<dd>Report quota for specified format (ie. don't perform format autodetection). Possible format names are: <b>vfsold</b> Original quota format with 16-bit UIDs / GIDs, <b>vfsv0</b> Quota format with 32-bit UIDs / GIDs, 64-bit space usage, 32-bit inode usage and limits, <b>vfsv1</b> Quota format with 64-bit quota limits and usage, <b>xfs</b> (quota on XFS filesystem)</dd> 
<dt><b>-a, --all</b></dt> 
<dd>All automatically mounted (no <b>noauto</b> option) non-NFS filesystems in <b>/etc/fstab</b> with quotas will have their quotas turned on. This is normally used at boot time to enable quotas.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Display a message for each filesystem where quotas are turned on.</dd> 
<dt><b>-u, --user</b></dt> 
<dd>Manipulate user quotas. This is the default.</dd> 
<dt><b>-g, --group</b></dt> 
<dd>Manipulate group quotas.</dd> 
<dt><b>-P, --project</b></dt> 
<dd>Manipulate project quotas.</dd> 
<dt><b>-p, --print-state</b></dt> 
<dd>Instead of turning quotas on just print state of quotas (ie. whether. quota is on or off)</dd> 
<dt><b>-x, --xfs-command enforce</b></dt> 
<dd>Switch on limit enforcement for XFS filesystems. This is the default action for any XFS filesystem. This option is only applicable to XFS, and is silently ignored for other filesystem types.</dd> 
<dt><b>-f, --off</b></dt> 
<dd>Make <b>quotaon</b> behave like being called as <b>quotaoff</b>.</dd>
</dl> <h3>quotaoff</h3>
<dl> 
<dt><b>-F, --format=<i>format-name</i></b></dt> 
<dd>Report quota for specified format (ie. don't perform format autodetection). Possible format names are: <b>vfsold</b> (version 1 quota), <b>vfsv0</b> (version 2 quota), <b>xfs</b> (quota on XFS filesystem)</dd> 
<dt><b>-a, --all</b></dt> 
<dd>Force all filesystems in <b>/etc/fstab</b> to have their quotas disabled.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Display a message for each filesystem affected.</dd> 
<dt><b>-u, --user</b></dt> 
<dd>Manipulate user quotas. This is the default.</dd> 
<dt><b>-g, --group</b></dt> 
<dd>Manipulate group quotas.</dd> 
<dt><b>-P, --project</b></dt> 
<dd>Manipulate project quotas.</dd> 
<dt><b>-p, --print-state</b></dt> 
<dd>Instead of turning quotas off just print state of quotas (ie. whether. quota is on or off)</dd> 
<dt><b>-x, --xfs-command delete</b></dt> 
<dd>Free up the space used to hold quota information (maintained internally) within XFS. This option is only applicable to XFS, and is silently ignored for other filesystem types. It can only be used on a filesystem with quota previously turned off.</dd> 
<dt><b>-x, --xfs-command enforce</b></dt> 
<dd>Switch off limit enforcement for XFS filesystems (perform quota accounting only). This is the default action for any XFS filesystem. This option is only applicable to XFS, and is silently ignored for other filesystem types.</dd> 
<dt><b>-x, --xfs-command account</b></dt> 
<dd>This option can be used to disable quota accounting. It is not possible to enable quota accounting by quota tools. Use <i><a href="/docs/linux/man/8-mount/">mount</a></i>(8) for that. This option is only applicable to XFS filesystems, and is silently ignored for other filesystem types.</dd>
</dl> <h2>NOTES ON XFS FILESYSTEMS</h2>
<p>To enable quotas on an XFS filesystem, use <i><a href="/docs/linux/man/8-mount/">mount</a></i>(8) or <b>/etc/fstab</b> quota option to enable both accounting and limit enforcement. <b>quotaon</b> utility cannot be used for this purpose.</p>
<p>Turning on quotas on an XFS root filesystem requires the quota mount options be passed into the kernel at boot time through the Linux <b>rootflags</b> boot option.</p>
<p>To turn off quota limit enforcement on any XFS filesystem, first make sure that quota accounting and enforcement are both turned on using <b>repquota -v</b> <i>filesystem</i>. Then, use <b>quotaoff -v</b> <i>filesystem</i> to disable limit enforcement. This may be done while the filesystem is mounted.</p>
<p>Turning on quota limit enforcement on an XFS filesystem is achieved using <b>quotaon -v</b> <i>filesystem</i>. This may be done while the filesystem is mounted.</p> <h2>FILES</h2>
<dl> 
<dt><b>aquota.user or aquota.group</b></dt> 
<dd>quota file at the filesystem root (version 2 quota, non-XFS filesystems)</dd> 
<dt><b>quota.user or quota.group</b></dt> 
<dd>quota file at the filesystem root (version 1 quota, non-XFS filesystems)</dd> 
<dt><b>/etc/fstab</b></dt> 
<dd>default filesystems</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5), <b><a href="/docs/linux/man/8-quota_nld/">quota_nld</a></b>(8), <b><a href="/docs/linux/man/8-repquota/">repquota</a></b>(8), <b><a href="/docs/linux/man/8-warnquota/">warnquota</a></b>(8)</p>
