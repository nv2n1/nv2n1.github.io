---
title: "lfs-setdirstripe(1)"
name: "lfs-setdirstripe"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-setdirstripe/"
description: "lfs setdirstripe, mkdir – set striping pattern of a directory."
---

<p>lfs setdirstripe, mkdir – set striping pattern of a directory.</p> <h2>SYNOPSIS</h2>
<pre><code>lfs setdirstripe [-cCdDhHioTxX] DIR...</code></pre><h2>DESCRIPTION</h2>
<p>Create a striped directory with specified striping pattern. This <b>lfs</b> sub-command is similar to <b>lfs setstripe</b>, but is used to create a striped directory or set the default layout for subdirectories. Can also be used to create directory with a foreign (free format) striping pattern (see <b>--foreign</b> and <b>--xattr</b> options). <b>lfs mkdir</b> is an alias for this command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>-T</b>, <b>--mdt-count</b>=<i>COUNT</i></dt> 
<dd>Stripe the new directory over <i>COUNT</i> MDTs.</dd> 
<dt><b>-C, <b>--overstripe-count </b><i>STRIPE_COUNT</i></b></dt> 
<dd>The number of stripes to create, creating &gt; 1 stripe MDT if <i>STRIPE_COUNT</i> exceeds the number of MDTs in the file system. <b>0 </b>means to use the filesystem-wide default stripe count (default 1). While negative value <b>-N </b> means <b>N </b>stripes per available MDT. <b>-1 </b>allocates one stripe per MDT, values of -2, -3, -4, and -5 allocate 2, 3, 4, and 5 stripes per MDT, respectively. The maximum allowable multiplier is currently <b>-5</b>.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage message.</dd> 
<dt><b>-i</b>, <b>--mdt-index</b>=<i>START_MDT_INDEX</i>[,<i>MDT_INDEX</i><b><i>...]</i></b></dt> 
<dd>Use the MDT whose index is <i>START_MDT_INDEX</i> as the master/starting MDT for the directory. If multiple <i>MDT_INDEX</i> values are given, then the stripes will be allocated on the specified MDT indices. If <b>-1</b> (default) is used, the client will round-robin subdirectory creation across all MDTs if their free space is within <b>lod.*.mdt_qos_threshold_rr</b> percent of each other, otherwise the client will prefer to select <b>COUNT</b> MDT(s) proportional to the free space and inodes on each. <p>Providing multiple <i>MDT_INDEX</i> values while trying to set the default striping pattern of subdirectories using <b>-D</b> will not load balance subdirectory creation amongst the MDTs. Instead, this will cause all new subdirectories to be striped across all of the specified MDTs. This is discouraged and can lead to filesystem problems if too many striped directories are created. To do this anyway, <b>-c N</b> must also be specified, where <b>N</b> matches the number of MDT indices given.</p> </dd> 
<dt><b>-H</b>, <b>--mdt-hash</b>=<i>HASH_TYPE</i></dt> 
<dd>Use <i>hash_type</i> for the striped directory.</dd>
</dl> <dl> 
<dt><b>crush</b></dt> 
<dd>CRUSH hash algorithm. This is a consistent hash algorithm, so minimum sub files need to relocate during directory restripe.</dd> 
<dt><b>fnv_1a_64</b></dt> 
<dd>Fowler-Noll-Vo (FNV-1a) hash algorithm. This provides reasonably uniform, but not cryptographically strong, hashing of the filename. (default)</dd> 
<dt><b>all_char</b></dt> 
<dd>Sum of ASCII characters modulo number of MDTs. This provides weak hashing of the filename, and is suitable for only testing or when the input is known to have perfectly uniform distribution (e.g. sequential numbers).</dd>
</dl> <dl> 
<dt><b>-d</b>, <b>--delete</b></dt> 
<dd>Delete the default striping layout from the directory. New subdirectories created in this directory will inherit the global default directory layout (by default they will not be striped).</dd> 
<dt><b>-D</b>, <b>--default</b></dt> 
<dd>Set the default striping pattern of subdirectories. Newly created sub-directories will use the new default striping pattern, but existing sub-directories will not be affected. The newly created sub-directories will also inherit the specified default striping pattern. <p>Note that striping all directories across all MDTs by default is <b>not</b> recommended at this time, as the clients will have to do more RPCs to create and access each directory, hurting performance rather than improving it. Default striped directories are preferred only for parent directories where large subdirectories will be created (e.g. file-per-process job output directories). Instead, using <b>-c 1 -i -1</b> on top-level directories balances mkdir therein over MDTs automatically without causing all subdirectories to be remote by default.</p> </dd> 
<dt><b>-o</b>, <b>--mode</b>=<i>MODE</i></dt> 
<dd>Set the file access permissions of the new directory to the specified numeric <i>MODE</i> (typically octal), as with <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1). It is not affected by the current <b><a href="/docs/linux/man/1-umask/">umask</a></b>(1p).</dd> 
<dt><b>--foreign[=type]</b></dt> 
<dd>Create a directory with a foreign (non-Lustre/free format, see <b>--xattr</b> option) striping. Where <b>type</b> specifies a known foreign type (like <b>none</b> , <b>symlink</b> , ...) or a 32-bit numeric type.</dd> 
<dt><b>--flags</b>=<i>&lt;hex&gt;</i></dt> 
<dd>Specify a numeric bitmask of type-specific layout flags for the foreign layout.</dd> 
<dt><b>-x</b>, <b>--xattr</b>=<i>STRING</i></dt> 
<dd>Specify a string to be used as a foreign (free format) striping.</dd> 
<dt><b>-X</b>, <b>--max-inherit</b>=<b><i>MAX_INHERIT</i></b></dt> 
<dd>Set the inherit depth of default directory layout. If non-zero, then <i>MAX_INHERIT</i> is the number of subdirectory levels for which this default layout is inherited, up to a maximum of 250 levels, and is decremented by one when copying the default layout to each new subdirectory, until zero and the default layout is no longer copied. A <i>MAX_INHERIT</i> of -1 means the default layout is inherited for all subdirectories.</dd> 
<dt><b>--max-inherit-rr</b>=<b><i>MAX_INHERIT_RR</i></b></dt> 
<dd>Set the round-robin inherit depth of the default directory layout, only when <i>START_MDT_INDEX</i> is -1. If <i>MAX_INHERIT_RR</i> is zero (unset), then new subdirectories are preferentially created on MDTs with more free space and inodes if the MDTs are imbalanced. If non-zero, then <i>MAX_INHERIT_RR</i> is the number of subdirectory levels, up to a maximum of 250 levels, for which new subdirectories will be created in a round-robin manner across all available MDTs, rather than using MDT space balancing for new subdirectories. Otherwise, <i>MAX_INHERIT_RR</i> is decremented by one when copying the default layout to each new subdirectory, until zero and round-robin is no longer used. It may be useful to set <i>MAX_INHERIT_RR</i> to 2 or 3 when setting the default directory layout on the root of a <b>new</b> filesystem, so that top-level subdirectories are immediately spread across MDTs, rather than waiting for the MDTs to become imbalanced. Round-robin subdirectory creation is unlikely to be useful for existing filesystems that already have many files and imbalanced MDTs, since space balancing will already happen, and this will unnecessarily increase the number of remote subdirectories (increasing overhead) without any benefit.</dd>
</dl> <h2>NOTE</h2>
<p>If neither <b>-c</b> or <b>-i</b> are specified, <b>lfs mkdir</b> will default to <b>-c 1 -i -1</b> and create the directory on an MDT that is less full than the others.</p>
<p>The <b>lfs setdirstripe</b> command is only usable by root unless the <b>mdt.*.enable_remote_dir_gid</b> is set on the MDS via <b>lctl set_param</b> to be either a non-zero numeric GID to limit it to a single group (e.g. the <b>operator </b>or<b> admin</b> GID), or <b>-1</b> to allow any user/group to create remote directories. By default, it is <b>0</b> to limit remote/striped directories to only the root user.</p>
<p>The root directory of the file system is on MDT0000, and a filesystem-wide default directory layout is set on it by default: <b>lfs setdirstripe -D -i -1 -c 1 --max-inherit -1 --max-inherit-rr 3</b> , which is a space balanced directory layout, therefore new directories will be created on all MDTs by inode and space usage, and the top three level of new directories will be created in roundrobin mode if system is balanced. If user doesn't want automatic space balance, deleting this default directory layout won't work, because it will be recreated if not set, instead user can run <b>lfs setdirstripe -D -i -1 -c 1 --max-inherit 1 &lt;mountpoint&gt;</b> to limit space balance in the top level, or run <b>lfs setdirstripe -D -i 0 -c 1 --max-inherit 1 &lt;mountpoint&gt;</b> to disable it.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>$ lfs setdirstripe -c 2 -i 1 -H all_char /mnt/lustre/dir1</b></dt> 
<dd>This creates a directory striped on two MDTs, whose first stripe is on <b>MDT0001</b> (MDT index 1), and whose hash type is <b>all_char</b>.</dd> 
<dt><b>$ lfs mkdir --foreign=symlink --xattr PUUID/CUUID /mnt/lustre/dir1</b></dt> 
<dd>This creates <b>dir1</b> with foreign (non-lustre/free format) <b>PUUID/CUUID</b> striping/LMV EA value (symlink type).</dd>
</dl> <h2>AVAILABILITY</h2>
<p>The <b>lfs setdirstripe</b> command is part of the Lustre filesystem.</p> <h2>SEE ALSO</h2>
<p><b>lctl</b>(8), <b>lfs</b>(1), <b>lfs-getdirstripe</b>(1), <b>lfs-setstripe</b>(1), <b>lustre</b>(7)</p>
