---
title: "gfs2(5)"
name: "gfs2"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gfs2/"
description: "gfs2 – GFS2 reference guide"
---

<p>gfs2 – GFS2 reference guide</p>
 <h2>SYNOPSIS</h2>
<pre><code>Overview of the GFS2 filesystem</code></pre><h2>DESCRIPTION</h2>
<p>GFS2 is a clustered filesystem, designed for sharing data between multiple nodes connected to a common shared storage device. It can also be used as a local filesystem on a single node, however since the design is aimed at clusters, that will usually result in lower performance than using a filesystem designed specifically for single node use.</p>
<p>GFS2 is a journaling filesystem and one journal is required for each node that will mount the filesystem. The one exception to that is spectator mounts which are equivalent to mounting a read-only block device and as such can neither recover a journal or write to the filesystem, so do not require a journal assigned to them.</p>
<p>The GFS2 documentation has been split into a number of sections:</p>
<p><b><a href="/docs/linux/man/8-mkfs-gfs2/">mkfs.gfs2</a></b>(8) Create a GFS2 filesystem <br/> <b><a href="/docs/linux/man/8-fsck-gfs2/">fsck.gfs2</a></b>(8) The GFS2 filesystem checker <br/> <b><a href="/docs/linux/man/8-gfs2_grow/">gfs2_grow</a></b>(8) Growing a GFS2 filesystem <br/> <b><a href="/docs/linux/man/8-gfs2_jadd/">gfs2_jadd</a></b>(8) Adding a journal to a GFS2 filesystem <br/> <b><a href="/docs/linux/man/8-tunegfs2/">tunegfs2</a></b>(8) Tool to manipulate GFS2 superblocks <br/> <b><a href="/docs/linux/man/8-gfs2_edit/">gfs2_edit</a></b>(8) A GFS2 debug tool (use with caution)</p>
 <h2>MOUNT OPTIONS</h2>
<dl> 
<dt><b>lockproto=</b><i>LockProtoName</i></dt> 
<dd>This specifies which inter-node lock protocol is used by the GFS2 filesystem for this mount, overriding the default lock protocol name stored in the filesystem's on-disk superblock. <p>The <i>LockProtoName</i> must be one of the supported locking protocols, currently these are <i>lock_nolock</i> and <i>lock_dlm</i>.</p> <p>The default lock protocol name is written to disk initially when creating the filesystem with <b><a href="/docs/linux/man/8-mkfs-gfs2/">mkfs.gfs2</a></b>(8), -p option. It can be changed on-disk by using the <b><a href="/docs/linux/man/8-tunegfs2/">tunegfs2</a></b>(8) command.</p> <p>The <b>lockproto</b> mount option should be used only under special circumstances in which you want to temporarily use a different lock protocol without changing the on-disk default. Using the incorrect lock protocol on a cluster filesystem mounted from more than one node will almost certainly result in filesystem corruption.</p> </dd> 
<dt><b>locktable=</b><i>LockTableName</i></dt> 
<dd>This specifies the identity of the cluster and of the filesystem for this mount, overriding the default cluster/filesystem identify stored in the filesystem's on-disk superblock. The cluster/filesystem name is recognized globally throughout the cluster, and establishes a unique namespace for the inter-node locking system, enabling the mounting of multiple GFS2 filesystems. <p>The format of <i>LockTableName</i> is lock-module-specific. For <i>lock_dlm</i>, the format is <i>clustername:fsname</i>. For <i>lock_nolock</i>, the field is ignored.</p> <p>The default cluster/filesystem name is written to disk initially when creating the filesystem with <b><a href="/docs/linux/man/8-mkfs-gfs2/">mkfs.gfs2</a></b>(8), -t option. It can be changed on-disk by using the <b><a href="/docs/linux/man/8-tunegfs2/">tunegfs2</a></b>(8) command.</p> <p>The <b>locktable</b> mount option should be used only under special circumstances in which you want to mount the filesystem in a different cluster, or mount it as a different filesystem name, without changing the on-disk default.</p> </dd> 
<dt><b>localflocks</b></dt> 
<dd>This flag tells GFS2 that it is running as a local (not clustered) filesystem, so it can allow the kernel VFS layer to do all flock and fcntl file locking. When running in cluster mode, these file locks require inter-node locks, and require the support of GFS2. When running locally, better performance is achieved by letting VFS handle the whole job. <p>This is turned on automatically by the lock_nolock module.</p> </dd> 
<dt><b>errors=</b><i>[panic|withdraw]</i></dt> 
<dd>Setting errors=panic causes GFS2 to oops when encountering an error that would otherwise cause the mount to withdraw or print an assertion warning. The default setting is errors=withdraw. This option should not be used in a production system. It replaces the earlier <b>debug</b> option on kernel versions 2.6.31 and above.</dd> 
<dt><b>acl</b></dt> 
<dd>Enables POSIX Access Control List <b><a href="/docs/linux/man/5-acl/">acl</a></b>(5) support within GFS2.</dd> 
<dt><b>spectator</b></dt> 
<dd>Mount this filesystem using a special form of read-only mount. The mount does not use one of the filesystem's journals. The node is unable to recover journals for other nodes.</dd> 
<dt><b>norecovery</b></dt> 
<dd>A synonym for spectator</dd> 
<dt><b>suiddir</b></dt> 
<dd>Sets owner of any newly created file or directory to be that of parent directory, if parent directory has S_ISUID permission attribute bit set. Sets S_ISUID in any new directory, if its parent directory's S_ISUID is set. Strips all execution bits on a new file, if parent directory owner is different from owner of process creating the file. Set this option only if you know why you are setting it.</dd> 
<dt><b>quota=</b><i>[off/account/quiet/on]</i></dt> 
<dd>Turns quotas on or off for a filesystem. Setting the quotas to be in the &quot;account&quot; state causes the per UID/GID usage statistics to be correctly maintained by the filesystem, limit and warn values are ignored. The &quot;quiet&quot; state is equivalent to &quot;on&quot;, without writing warnings about soft and hard quota limits to the system log. The default value is &quot;off&quot;.</dd> 
<dt><b>discard</b></dt> 
<dd>Causes GFS2 to generate &quot;discard&quot; I/O requests for blocks which have been freed. These can be used by suitable hardware to implement thin-provisioning and similar schemes. This feature is supported in kernel version 2.6.30 and above.</dd> 
<dt><b>barrier</b></dt> 
<dd>This option, which defaults to on, causes GFS2 to send I/O barriers when flushing the journal. The option is automatically turned off if the underlying device does not support I/O barriers. We highly recommend the use of I/O barriers with GFS2 at all times unless the block device is designed so that it cannot lose its write cache content (e.g. its on a UPS, or it doesn't have a write cache)</dd> 
<dt><b>commit=</b><i>secs</i></dt> 
<dd>This is similar to the ext3 <b>commit=</b> option in that it sets the maximum number of seconds between journal commits if there is dirty data in the journal. The default is 60 seconds. This option is only provided in kernel versions 2.6.31 and above.</dd> 
<dt><b>data=</b><i>[ordered|writeback]</i></dt> 
<dd>When data=ordered is set, the user data modified by a transaction is flushed to the disk before the transaction is committed to disk. This should prevent the user from seeing uninitialized blocks in a file after a crash. Data=writeback mode writes the user data to the disk at any time after it's dirtied. This doesn't provide the same consistency guarantee as ordered mode, but it should be slightly faster for some workloads. The default is ordered mode.</dd> 
<dt><b>meta</b></dt> 
<dd>This option results in selecting the meta filesystem root rather than the normal filesystem root. This option is normally only used by the GFS2 utility functions. Altering any file on the GFS2 meta filesystem may render the filesystem unusable, so only experts in the GFS2 on-disk layout should use this option.</dd> 
<dt><b>quota_quantum=</b><i>secs</i></dt> 
<dd>This sets the number of seconds for which a change in the quota information may sit on one node before being written to the quota file. This is the preferred way to set this parameter. The value is an integer number of seconds greater than zero. The default is 60 seconds. Shorter settings result in faster updates of the lazy quota information and less likelihood of someone exceeding their quota. Longer settings make filesystem operations involving quotas faster and more efficient.</dd> 
<dt><b>statfs_quantum=</b><i>secs</i></dt> 
<dd>Setting statfs_quantum to 0 is the preferred way to set the slow version of statfs. The default value is 30 secs which sets the maximum time period before statfs changes will be syned to the master statfs file. This can be adjusted to allow for faster, less accurate statfs values or slower more accurate values. When set to 0, statfs will always report the true values.</dd> 
<dt><b>statfs_percent=</b><i>value</i></dt> 
<dd>This setting provides a bound on the maximum percentage change in the statfs information on a local basis before it is synced back to the master statfs file, even if the time period has not expired. If the setting of statfs_quantum is 0, then this setting is ignored.</dd> 
<dt><b>rgrplvb</b></dt> 
<dd>This flag tells gfs2 to look for information about a resource group's free space and unlinked inodes in its glock lock value block. This keeps gfs2 from having to read in the resource group data from disk, speeding up allocations in some cases. This option was added in the 3.6 Linux kernel. Prior to this kernel, no information was saved to the resource group lvb. <b>Note:</b> To safely turn on this option, all nodes mounting the filesystem must be running at least a 3.6 Linux kernel. If any nodes had previously mounted the filesystem using older kernels, the filesystem must be unmounted on all nodes before it can be mounted with this option enabled. This option does not need to be enabled on all nodes using a filesystem.</dd> 
<dt><b>loccookie</b></dt> 
<dd>This flag tells gfs2 to use location based readdir cookies, instead of its usual filename hash readdir cookies. The filename hash cookies are not guaranteed to be unique, and as the number of files in a directory increases, so does the likelihood of a collision. NFS requires readdir cookies to be unique, which can cause problems with very large directories (over 100,000 files). With this flag set, gfs2 will try to give out location based cookies. Since the cookie is 31 bits, gfs2 will eventually run out of unique cookies, and will fail back to using hash cookies. The maximum number of files that could have unique location cookies assuming perfectly even hashing and names of 8 or fewer characters is 1,073,741,824. An average directory should be able to give out well over half a billion location based cookies. This option was added in the 4.5 Linux kernel. Prior to this kernel, gfs2 did not add directory entries in a way that allowed it to use location based readdir cookies. <b>Note:</b> To safely turn on this option, all nodes mounting the filesystem must be running at least a 4.5 Linux kernel. If this option is only enabled on some of the nodes mounting a filesystem, the cookies returned by nodes using this option will not be valid on nodes that are not using this option, and vice versa. Finally, when first enabling this option on a filesystem that had been previously mounted without it, you must make sure that there are no outstanding cookies being cached by other software, such as NFS.  </dd>
</dl> <h2>SETUP</h2>
<p>GFS2 clustering is driven by the dlm, which depends on dlm_controld to provide clustering from userspace. dlm_controld clustering is built on corosync cluster/group membership and messaging. GFS2 also requires clustered lvm which is provided by lvmlockd or, previously, clvmd. Refer to the documentation for each of these components and ensure that they are configured before setting up a GFS2 filesystem. Also refer to your distribution's documentation for any specific support requirements.</p>
<p>Ensure that gfs2-utils is installed on all nodes which mount the filesystem as it provides scripts required for correct withdraw event response.</p>
<p><b>1. Create the gfs2 filesystem</b></p>
<p>mkfs.gfs2 -p lock_dlm -t cluster_name:fs_name -j num /path/to/storage</p>
<p>The cluster_name must match the name configured in corosync (and thus dlm). The fs_name must be a unique name for the filesystem in the cluster. The -j option is the number of journals to create; there must be one for each node that will mount the filesystem.</p>

<p><b>2. Mount the gfs2 filesystem</b></p>
<p>If you are using a clustered resource manager, see its documentation for enabling a gfs2 filesystem resource. Otherwise, run:</p>
<p>mount /path/to/storage /mountpoint</p>
<p>Run &quot;dlm_tool ls&quot; to verify the nodes that have each fs mounted.</p>

<p><b>3. Shut down</b></p>
<p>If you are using a clustered resource manager, see its documentation for disabling a gfs2 filesystem resource. Otherwise, run:</p>
<p>umount -a -t gfs2</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) and <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8) for general mount information, <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1) and <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2) for access permission flags, <b><a href="/docs/linux/man/5-acl/">acl</a></b>(5) for access control lists, <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) for volume management, <b><a href="/docs/linux/man/8-dlm_controld/">dlm_controld</a></b>(8), <b><a href="/docs/linux/man/8-dlm_tool/">dlm_tool</a></b>(8), <b><a href="/docs/linux/man/5-dlm-conf/">dlm.conf</a></b>(5), <b><a href="/docs/linux/man/8-corosync/">corosync</a></b>(8), <b><a href="/docs/linux/man/5-corosync-conf/">corosync.conf</a></b>(5),</p>
