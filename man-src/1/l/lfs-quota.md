---
title: "lfs-quota(1)"
name: "lfs-quota"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-quota/"
description: "lfs-quota – display quota limits and status for users, groups, or projects."
---

<p>lfs-quota – display quota limits and status for users, groups, or projects.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs quota</code></td> <td>[<b>--blocks</b>|<b>--busage</b>|<b>--space</b>] [<b>--block-softlimit</b>|<b>--bsoftlimit</b>] [<b>--block-hardlimit</b>|<b>--bhardlimit</b>] [<b>--block-grace</b>|<b>--bgrace</b>|<b>--btime</b>] [<b>-d</b>|<b>--delimiter</b> <i>DELIMITER</i>] [<b>--filesystem</b>|<b>--mount-point</b>] [<b>-h</b>|<b>--human-readable</b>] [<b>--inodes</b>|<b>--iusage</b>] [<b>--inode-softlimit</b>|<b>--isoftlimit</b>] [<b>--inode-hardlimit</b>|<b>--ihardlimit</b>] [<b>--inode-grace</b>|<b>--igrace</b>|<b>--itime</b>] [{<b>-o</b>|<b>--ost</b> <i>OBD_UUID</i>|<i>OST_IDX</i>}|{<b>-m</b>|<b>--mdt</b> <i>MDT_IDX</i>}] [<b>--pool</b> <i>OST_POOL_NAME</i>] [<b>-q</b>|<b>--quiet</b>] [{<b>-u</b>|<b>--user</b> <i>USER</i>}|{<i></i><b>-g</b>|<b>--group</b> <i>GROUP</i>}|{<i></i><b>-p</b>|<b>--projid</b> <i>PROJID</i>}] [<b>-v</b>|<b>--verbose</b>] [<i>MOUNT_POINT</i> ...]</td> </tr>
</table><table> <tr> <td><code>lfs quota</code></td> <td>{<b>-U</b>|<b>--default-usr</b>|<b>-G</b>|<b>--default-grp</b>|<b>-P</b>|<b>--default-prj</b>} [<i>MOUNT_POINT</i> ...]</td> </tr>
</table><table> <tr> <td><code>lfs quota</code></td> <td><b>-t</b>|<b>--times</b> {<b>-u</b>|<b>-g</b>|<b>-p</b>} [<i>MOUNT_POINT</i> ...]</td> </tr>
</table><table> <tr> <td><code>lfs quota</code></td> <td><b>-a</b>|<b>--all</b> {<b>-u</b>|<b>-g</b>|<b>-p</b>} [<b>-n</b>] [<b>-s</b> <i>START_QID</i>] [<b>-e</b> <i>END_QID</i>] [<b>--show-root</b>] [<i>MOUNT_POINT</i> ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><b>lfs quota </b>[<b><i>MOUNT_POINT</i></b><i> ...]</i></dt> 
<dd>Display disk usage and limits for individual users, groups, and projects for each MOUNT_POINT. An asterisk is displayed when the quota is exceeded. By default the statistics for the entire filesystem are displayed but individual MDTs and OSTs can be specified with the <b>--ost</b> or <b>--mdt</b> options. A user, group, or project ID can be specified. If user, group, and project are omitted, quotas for the current uid/gid/projid are shown. If no <i>MOUNT_POINT</i> is specified, quotas for all Lustre mountpoints will be shown.</dd> 
<dt><b>lfs quota </b>{<b>-U</b>|<b>-G</b>|<b>-P</b>} [<b><i>MOUNT_POINT</i></b><i> ...]</i></dt> 
<dd>Display default quota values for users, groups, or projects. This command requires superuser permissions.</dd> 
<dt><b>lfs quota -a</b> {<b>-u</b>|<b>-g</b>|<b>-p</b>} [<b>-n</b>] [<b>--show-root</b>] [<b><i>MOUNT_POINT</i></b><i> ...]</i></dt> 
<dd>Display disk usage and limits for all users, groups, or projects that exist across all mounted filesystems. <b>-n</b> display the numeric value of the quota IDs instead of its name <b>--start-qid</b> and <b>--end-qid</b> display the value of the quota IDs only in the select range. <b>--show-root</b> display root quota entry.</dd> 
<dt><b>lfs quota -t</b> {<b>-u</b>|<b>-g</b>|<b>-p</b>} [<b><i>MOUNT_POINT</i></b><i> ...]</i></dt> 
<dd>Display grace times for users, groups, or projects. Time values use the &quot;XX<b>w</b>XX<b>d</b>XX<b>h</b>XX<b>m</b>XX<b>s</b>&quot; format, which specifies weeks, days, hours, minutes, seconds.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--blocks</b>, <b>--busage</b>, <b>--space</b>, <b>--kbytes</b></dt> 
<dd>Print only the <b>kbytes</b>/<b>usage</b> column representing the block space usage. If other column options are specified, all specified columns will be printed.</dd> 
<dt><b>--block-softlimit</b>, <b>--bsoftlimit</b></dt> 
<dd>Print only the <b>bquota</b> column representing the block soft-limit. If other column options are specified, all specified columns will be printed.</dd> 
<dt><b>--block-hardlimit</b>, <b>--bhardlimit</b></dt> 
<dd>Print only the <b>blimit</b> column representing the block hard-limit. If other column options are specified, all specified columns will be printed.</dd> 
<dt><b>--blocks-grace</b>, <b>--bgrace</b>, <b>--btime</b></dt> 
<dd>Print only the <b>bgrace</b> column representing the block grace time. If other column options are specified, all specified columns will be printed.</dd> 
<dt><b>-d</b>, <b>--delimiter</b>=<b><i>DELIMITER</i></b></dt> 
<dd>Use the string <i>DELIMITER</i> as the column delimiter. This allows for easier parsing of the output, and could be used to put the output into CVS format for a spreadsheet.</dd> 
<dt><b>--filesystem</b>, <b>--mount-point</b></dt> 
<dd>Print only the <b>filesystem</b> column representing either the mount point or device name. If other column options are specified, all specified columns will be printed.</dd> 
<dt><b>-h</b>, <b>--human-readable</b></dt> 
<dd>This will change the formatting of block storage and time values. Without this option block storage values are in kilobytes and times are in seconds. With this option block storage values use the common metric binary suffixes <b>K</b>, <b>M</b>, <b>G</b>, <b>T</b>, <b>P</b>, and <b>E</b> which specify units of 2^10, 2^20, 2^30, 2^40, 2^50 and 2^60 bytes, respectively.</dd> 
<dt><b>--inodes</b>, <b>--iusage</b>, <b>--files</b></dt> 
<dd>Print only the <b>files</b> column representing the number of inodes used. If other column options are specified, all specified columns will be printed.</dd> 
<dt><b>--inode-softlimit</b>, <b>--isoftlimit</b></dt> 
<dd>Print only the <b>iquota</b> column representing the inode soft-limit. If other column options are specified, all specified columns will be printed.</dd> 
<dt><b>--inode-hardlimit</b>, <b>--ihardlimit</b></dt> 
<dd>Print only the <b>ilimit</b> column representing the inode hard-limit. If other column options are specified, all specified columns will be printed.</dd> 
<dt><b>--ilocks-grace</b>, <b>--igrace</b>, <b>--itime</b></dt> 
<dd>Print only the <b>igrace</b> column representing the inode grace time. If other column options are specified, all specified columns will be printed.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not display the table or column headers, all other information will be printed.</dd>
</dl> <h3>SINGLE QUOTA</h3>
<p>The following options are only available when none of <b>-a</b>, <b>-t</b>, <b>-U</b>, <b>-G</b>, and <b>-P</b> are specified.</p>
<dl> 
<dt><b>-g</b>, <b>--group</b> {<b><i>GROUP</i></b><i>|</i><b><i></i><i>GID</i></b><i>}</i></dt> 
<dd>Display quota information for group name <i>GROUP</i> or numeric <i>GID</i>. Can be used without specifying the mount point to get quota information from all filesystems for the specified <i>GROUP</i>|<i>GID</i>.</dd> 
<dt><b>-m</b>, <b>--mdt</b> <b><i>MDT_IDX</i></b></dt> 
<dd>Display quota information for MDT <i>MDT_IDX</i>.</dd> 
<dt><b>-o</b>, <b>--ost</b> <b><i>OST_IDX</i></b></dt> 
<dd>Display quota information for OST <i>OST_IDX</i>.</dd> 
<dt><b>--pool</b><i> POOL_NAME</i></dt> 
<dd>Display quota information for OST pool <i>POOL_NAME</i>.</dd> 
<dt><b>-p</b>, <b>--projid</b> {<b><i></i></b><i>PROJECT</i><b><i>|</i></b><i></i><i>PROJID</i><b><i>}</i></b></dt> 
<dd>Display quota information for project <i>PROJID</i>|<i>PROJNAME</i>. A username or group name can be used in place of <i>PROJNAME</i> by specifying <b>u:</b><i>USERNAME</i> or <b>user:</b><i>USERNAME</i> or <b>g:</b><i>GROUPNAME</i> or <b>group:</b><i>GROUPNAME</i> respectively, though this name will not be shown in place of the numeric ID. This can be used without specifying the mount point to get quota information from all filesystems for the specified <i>PROJID</i>.</dd> 
<dt><b>-u</b>, <b>--user</b> {<b><i>USER</i></b><i>|</i><b><i></i><i>UID</i></b><i>}</i></dt> 
<dd>Display quota information for user name <i>USER</i> or numeric <i>UID</i>. Can be used without specifying the mount point to get quota information from all filesystems for the specified <i>USER</i>|<i>UID</i>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display per-MDT and per-OST statistics in addition to the usual system wide data. An asterisk near the OST or MDT means that the quota is exceeded only for that specific target. The user is over the quota only if an asterisk is near the whole filesystem usage. Inactive target will also be printed but marked as &quot;inact&quot;.</dd>
</dl> <h3>ALL QUOTA</h3>
<p>These options are only available when <b>-a</b>|<b>--all</b> is specified.</p>
<dl> 
<dt><b>-e</b>, <b>--end-qid</b><i>END_QID</i></dt> 
<dd>Specify the end of a range for qids to be shown. If <i>START_QID</i> is not specified then the range will go from 0 to <i>END_QID.</i></dd> 
<dt><b>-s</b>, <b>--start-qid</b> <b><i>START_QID</i></b></dt> 
<dd>Specify the start of a range for qids to be shown. If <i>END_QID</i> is not specified then the range will go from <i>START_QID</i> until the qid with the highest value is printed.</dd> 
<dt><b>--show-root</b></dt> 
<dd>Display root quota entry. By default, it is skipped.</dd>
</dl> <h3>DEFAULT QUOTA</h3>
<dl> 
<dt><b>-G</b>, <b>--default-grp</b></dt> 
<dd>Display default group quota limit.</dd> 
<dt><b>-P</b>, <b>--default-prj</b></dt> 
<dd>Display default project quota limit.</dd> 
<dt><b>-U</b>, <b>--default-usr</b></dt> 
<dd>Display default user quota limit.</dd> 
<dt><b>--pool</b><i> POOL_NAME</i></dt> 
<dd>Display default quota information for OST pool <i>POOL_NAME</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Display quotas and usage for current user, group, and project:</p>
<pre><b>$ lfs quota /mnt/lustre</b>
</pre>
<p>Display quotas and usage for user 'bob':</p>
<pre><b># lfs quota -u bob /mnt/lustre</b>
</pre>
<p>Display default user quotas:</p>
<pre><b># lfs quota -U /mnt/lustre</b>
</pre>
<p>Display grace times for user quotas on /mnt/lustre:</p>
<pre><b>$ lfs quota -t -u /mnt/lustre</b>
</pre>
<p>Display quotas and usage for user <b>ivan</b> from the OST pool <b>flash_pool</b>:</p>
<pre><b># lfs quota -u ivan --pool flash_pool /mnt/lustre</b>
</pre>
<p>Display grace times for group quotas for the OST pool <b>flash_pool</b>:</p>
<pre><b>$ lfs quota -t -g --pool flash_pool /mnt/lustre</b>
</pre>
<p>Display only the filesystem blocks and inodes columns:</p>
<pre><b>$ lfs quota --filesystem --blocks --inodes</b>
Disk quotas for usr root (uid 0):
      Filesystem   kbytes   files
     /mnt/lustre     5236     308
    /mnt/lustre2     5236     308
Disk quotas for grp root (gid 0):
      Filesystem   kbytes   files
     /mnt/lustre     5236     308
    /mnt/lustre2     5236     308
</pre>
<p>Change the delimiter to make the table available in CVS format:</p>
<pre><b>$ lfs quota --delimiter=&quot;,&quot; /mnt/lustre</b>
Disk quotas for usr root (uid 0):
      Filesystem, kbytes, bquota, blimit, bgrace,  files, iquota, ilimit, igrace
     /mnt/lustre,   4360,      0,      0,      -,    265,      0,      0,      -
Disk quotas for grp root (gid 0):
      Filesystem, kbytes, bquota, blimit, bgrace,  files, iquota, ilimit, igrace
     /mnt/lustre,   4360,      0,      0,      -,    265,      0,      0,      -
</pre> <h2>AVAILABILITY</h2>
<p><b>lfs quota</b> is part of the <b>lustre</b>(7) filesystem package since release 1.7.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-project</b>(1), <b>lfs-setquota</b>(1), <b><a href="/docs/linux/man/5-projid/">projid</a></b>(5)</p>
