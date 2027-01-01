---
title: "lfs-setquota(1)"
name: "lfs-setquota"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-setquota/"
description: "lfs-setquota – set quota limits or grace time for users, groups or projects."
---

<p>lfs-setquota – set quota limits or grace time for users, groups or projects.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code></code></td> <td>lfs setquota {<b>-u</b>|<b>--user</b>|<b>-g</b>|<b>--group</b>|<b>-p</b>|<b>--projid</b>} <b><i></i></b><i>ID</i> [<b>--pool</b> <i>POOL_NAME</i>]</td> </tr>
</table><p>[-b|--block-softlimit BLOCK_SOFTLIMIT[KMGTPE]] [-B|--block-hardlimit BLOCK_HARDLIMIT[KMGTPE]] [-i|--inode-softlimit INODE_SOFTLIMIT[KMGTPE]] [-I|--inode-hardlimit INODE_HARDLIMIT[KMGTPE]] MOUNT_POINT</p><table> <tr> <td><code></code></td> <td><b>lfs setquota </b>{<b>-U</b>|<b>--default-usr</b> | <b>-G</b>|<b>--default-grp</b> | <b>-P</b>|<b>--default-prj</b>}</td> </tr>
</table><p>[--pool POOL_NAME] [-b|--block-softlimit BLOCK_SOFTLIMIT[KMGTPE]] [-B|--block-hardlimit BLOCK_HARDLIMIT[KMGTPE]] [-i|--inode-softlimit INODE_SOFTLIMIT[KMGTPE]] [-I|--inode-hardlimit INODE_HARDLIMIT[KMGTPE]] MOUNT_POINT</p><table> <tr> <td><code></code></td> <td><b>lfs setquota </b>{<b>-D</b>|<b>--default</b>} <b></b>{<b>-u</b>|<b>--user</b> | <b>-g</b>|<b>--group</b> | <b>-p</b>|<b>--projid</b>} <b></b>[<b>--pool</b> <i>POOL_NAME</i>] <i>ID MOUNT_POINT</i></td> </tr>
</table><table> <tr> <td><code></code></td> <td><b>lfs setquota --delete </b>{<b>-u</b>|<b>--user</b> | <b>-g</b>|<b>--group</b> | <b>-p</b>|<b>--projid</b>} <b></b><i>ID MOUNT_POINT</i></td> </tr>
</table><table> <tr> <td><code></code></td> <td><b>lfs setquota </b>{<b>-t</b>|<b>--times</b>} {<b>-u</b>|<b>-g</b>|<b>-p</b>} [<b>--pool </b><i>POOL_NAME</i>]</td> </tr>
</table><p>[-b|--block-grace BLOCK_GRACE_TIME] [-i|--inode-grace INODE_GRACE_TIME] MOUNT_POINT</p><table> <tr> <td><code></code></td> <td><b>lfs setquota --reset </b>{<b>-u</b>|<b>--user</b>|<b>-g</b>|<b>--group</b>|<b>-p</b>|<b>--projid</b>} <b></b><i>ID MOUNT_POINT</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><b>lfs setquota </b>{<b>-u</b>|<b>-g</b>|<b>-p</b>} ...</dt> 
<dd>Command sets the filesystem quotas for the specified user, group, or project <i>ID</i> respectively.</dd>
</dl>
<p>Quota limits should be configured large enough so that each OST and MDT in the filesystem can allocate multiple of the minimum block and inode units. If the limits are set too low, applications may see EDQUOT (quota exceeded) errors before they can use a meaningful portion of their assigned quota due to fragmentation of the quota units across multiple targets.</p>
<p>Quota block limit enforcement is not strict, especially with cached writes, and as such minimum quota limits are recommended to be GiB in size to ensure the limit enforcement error is not a significant fraction of the quota itself.</p>
<dl> 
<dt><b>lfs setquota </b>{<b>-U</b>|<b>-G</b>|<b>-P</b>} ...</dt> 
<dd>Set the filesystem default limits for user, group, project quota type. If set, users/groups/projects without specific quota limits will use the default quota limits automatically.</dd> 
<dt><b>lfs setquota --default </b>...</dt> 
<dd>Change the specified user, group, or project <i>ID</i> to use the default quota limits instead of explicitly specified limits. Such ID inherits new default quota limits, if they are changed.</dd> 
<dt><b>lfs setquota --delete </b>...</dt> 
<dd>Delete the unused user, group, or project <i>ID</i> from the quota database so that it is no longer reported.</dd> 
<dt><b>lfs setquota --reset </b></dt> 
<dd>Recalculate the quota accounting for the specified user, group, or project <i>ID</i> in case of inconsistencies in the aggregate quota stored in the main quota database.</dd> 
<dt><b>lfs setquota --times </b><i>...</i></dt> 
<dd>Set the filesystem quota grace time for all users, groups, or projects for the block and inode limits. This is intended to allow users to exceed the quota limit for a short time to complete their work without having to grant each user a larger quota limit.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--block-softlimit</b> <b><i>BLOCK_SOFTLIMIT</i></b></dt> 
<dd>Specify block softlimit, zero means unlimited. Block limits unit is kilobyte (1024) by default, and block limits are always kilobyte-granular (even if specified in bytes). Block limits can be specified with a <b>K</b>, <b>M</b>, <b>G</b>, <b>T</b>, <b>P</b>, or <b>E</b> suffix to specify units of 2^10, 2^20, 2^30, 2^40, 2^50 and 2^60 bytes respectively.</dd> 
<dt><b>-B</b>, <b>--block-hardlimit</b> <b><i>BLOCK_HARDLIMIT</i></b></dt> 
<dd>Specify block hardlimit, zero means unlimited. The block hardlimit should be greater than the block softlimit if it is being specified.</dd> 
<dt><b>-b</b>, <b>--block-grace</b> {<b>notify</b>|<b><i>BLOCK_GRACE_TIME</i></b><i>}</i></dt> 
<dd>Specify grace time for block quota in seconds, when used with <b>--times</b> option. The <i>BLOCK_GRACE_TIME</i> is a global value that can take two forms:</dd>
</dl> <dl> 
<dt><i>BLOCK_GRACE_TIME</i></dt> 
<dd>indicates the time in seconds that the soft quota limit can be exceeded before users are prevented from creating new files or consuming more space. This is intended to allow users to exceed the quota limit for a short time to complete their work without having to grant each user a larger quota limit.</dd> 
<dt><b>notify</b></dt> 
<dd>informs users that are exceeding their soft quota limit ('<b>*</b>' in the quota output) that they are nearing their hard quota limit, but does not block new writes until the hard quota limit is reached. The soft quota state is reset once the user, group, or project reduces their space usage or file count below the soft quota limit. Grace time is specified in &quot;XXwXXdXXhXXmXXs&quot; format or as an integer seconds value. The maximum is 2^48 - 1 seconds.</dd>
</dl> <dl> 
<dt><b>--delete</b></dt> 
<dd>Delete the unused user, group, or project <i>ID</i> limit from the quota database.</dd> 
<dt><b>-D</b>, <b>--default</b></dt> 
<dd>Set the specified user/group/project <i>ID</i> to use the default quota limits.</dd> 
<dt><b>-g</b>, <b>--group</b> <b><i>GROUPNAME</i></b><i>|</i><b><i></i><i>GID</i></b></dt> 
<dd>Set group quota for name <i>GROUPNAME</i> or numeric <i>GID</i>.</dd> 
<dt><b>-G</b>, <b>--default-grp</b></dt> 
<dd>Set default group quota limit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage message.</dd> 
<dt><b>-i</b>, <b>--inode-softlimit</b> <b><i>INODE_SOFTLIMIT</i></b></dt> 
<dd>Specify inode softlimit, zero means unlimited. It is recommended to specify inode limits in multiples of 1024.</dd> 
<dt><b>-I</b>, <b>--inode-hardlimit</b> <b><i>INODE_HARDLIMIT</i></b></dt> 
<dd>Specify inode hardlimit, zero means unlimited. The inode hardlimit should be greater than inode softlimit when it's being specified.</dd> 
<dt><b>-i</b>, <b>--inode-grace</b> {<b>notify</b>|<b><i>INODE_GRACE_TIME</i></b><i>}</i></dt> 
<dd>Specify grace time for inode quota in seconds, when used with <b>--times</b> option. See the <b>--block-grace-time</b> option for a detailed description of the <i>INODE_GRACE_TIME</i> argument.</dd> 
<dt><b>-p</b>, <b>--projid</b> <b><i>PROJECT_NAME</i></b><i>|</i><b><i></i><i>PROJID</i></b></dt> 
<dd>Set project quota for <i>PROJECT_NAME</i> (from the <b>/etc/projid</b>(5) file) or the numeric <i>PROJID</i>.</dd> 
<dt><b>-P</b>, <b>--default-prj</b></dt> 
<dd>Set default project quota limit.</dd> 
<dt><b>--pool</b> <b><i>POOL_NAME</i></b></dt> 
<dd>Set quota per OST pool <i>POOL_NAME</i>.</dd> 
<dt><b>-r</b>, <b>--reset</b></dt> 
<dd>Reset the internal quota data of the user|group|project quota. It can be used to fix quota in an inconsistent database (such as quota grant).</dd> 
<dt><b>-t</b>, <b>--times</b></dt> 
<dd>Set quota grace times.</dd> 
<dt><b>-u</b>, <b>--user</b> <b><i>USERNAME</i></b><i>|</i><b><i></i><i>UID</i></b></dt> 
<dd>Set user quota for <i>USERNAME</i> or numeric <i>UID</i>.</dd> 
<dt><b>-U</b>, <b>--default-usr</b></dt> 
<dd>Set default user quota limit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Set quotas of user `bob': 8 TiB block hardlimit and 6 TiB block softlimit:</p>
<pre><b># lfs setquota -u bob --block-softlimit 6T --block-hardlimit 8T /mnt/lustre</b>
</pre>
<p>Set quotas of user `bob' to use default quota setting:</p>
<pre><b># lfs setquota -u bob --default /mnt/lustre</b>
</pre>
<p>Set system default user quota 64 GiB block softlimit and 80 GiB block hardlimit:</p>
<pre><b># lfs setquota -U --block-softlimit 64G --block-hardlimit 80G /mnt/lustre</b>
</pre>
<p>Set grace times for user quotas: 36000 seconds for block quotas, 1 week and 4 days for inode quotas:</p>
<pre><b># lfs setquota -t -u --block-grace 36000 --inode-grace 1w4d /mnt/lustre</b>
</pre>
<p>Set hard block limit 1 TiB for user 'ivan' per pool 'flash_pool':</p>
<pre><b># lfs setquota -u ivan --pool flash_pool -B 1T /mnt/lustre</b>
</pre>
<p>Set grace time 10000 seconds for block quotas per pool 'flash_pool':</p>
<pre><b># lfs setquota -t -u --block-grace 10000 --pool flash_pool /mnt/lustre</b>
</pre>
<p>Delete unused user 'jack':</p>
<pre><b># lfs setquota -u jack --delete /mnt/lustre</b>
</pre>
<p>Reset the quota usage for user 'chad' that is having problems:</p>
<pre><b># lfs setquota -u chad -r /mnt/lustre</b>
</pre> <h2>AVAILABILITY</h2>
<p>The <b>lfs setquota</b> command is part of the <b>lustre</b>(7) filesystem package since release 1.5.0.</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-project</b>(1), <b>lfs-quota</b>(1), <b>mdt.enable_chprojid_gid</b>(4)</p>
