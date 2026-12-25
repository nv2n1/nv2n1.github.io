---
title: "btrfs-subvolume(8)"
name: "btrfs-subvolume"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-subvolume/"
description: "btrfs-subvolume – manage btrfs subvolumes"
---

<p>btrfs-subvolume – manage btrfs subvolumes</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs subvolume &lt;subcommand&gt; [&lt;args&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>btrfs subvolume</b> is used to create/delete/list/show btrfs subvolumes and snapshots.</p>
<p>A BTRFS subvolume is a part of filesystem with its own independent file/directory hierarchy and inode number namespace. Subvolumes can share file extents. A snapshot is also subvolume, but with a given initial content of the original subvolume. A subvolume has always inode number 256 (see more in Inode numbers (in Subvolumes) &lt;Subvolumes//#subvolume-inode-numbers&gt;).</p>
<p><b>Note:</b></p> <p>A subvolume in BTRFS is not like an LVM logical volume, which is block-level snapshot while BTRFS subvolumes are file extent-based.</p><p>A subvolume looks like a normal directory, with some additional operations described below. Subvolumes can be renamed or moved, nesting subvolumes is not restricted but has some implications regarding snapshotting. The numeric id (called <i>subvolid</i> or <i>rootid</i>) of the subvolume is persistent and cannot be changed.</p>
<p>A subvolume in BTRFS can be accessed in two ways:</p> <ul> <li>like any other directory that is accessible to the user</li> <li>like a separately mounted filesystem (options <i>subvol</i> or <i>subvolid</i>)</li>
</ul><p>In the latter case the parent directory is not visible and accessible. This is similar to a bind mount, and in fact the subvolume mount does exactly that.</p>
<p>A freshly created filesystem is also a subvolume, called <i>top-level</i>, internally has an id 5. This subvolume cannot be removed or replaced by another subvolume. This is also the subvolume that will be mounted by default, unless the default subvolume has been changed (see btrfs subvolume set-default).</p>
<p>A snapshot is a subvolume like any other, with given initial content. By default, snapshots are created read-write. File modifications in a snapshot do not affect the files in the original subvolume.</p>
<p>Subvolumes can be given capacity limits, through the qgroups/quota facility, but otherwise share the single storage pool of the whole btrfs filesystem. They may even share data between themselves (through deduplication or snapshotting).</p>
<p><b>Note:</b></p> <p>A snapshot is not a backup: snapshots work by use of BTRFS' copy-on-write behaviour. A snapshot and the original it was taken from initially share all of the same data blocks. If that data is damaged in some way (cosmic rays, bad disk sector, accident with dd to the disk), then the snapshot and the original will both be damaged. Snapshots are useful to have local online &quot;copies&quot; of the filesystem that can be referred back to, or to implement a form of deduplication, or to fix the state of a filesystem for making a full backup without anything changing underneath it. They do not in themselves make your data any safer.</p><h2>SUBVOLUME FLAGS</h2>
<p>The subvolume flag currently implemented is the <i>ro</i> property (read-only status). Read-write subvolumes have that set to <i>false</i>, snapshots as <i>true</i>. In addition to that, a plain snapshot will also have last change generation and creation generation equal.</p>
<p>Read-only snapshots are building blocks of incremental send (see <a href="/docs/linux/man/8-btrfs-send/">btrfs-send</a>(8) &lt;&gt;) and the whole use case relies on unmodified snapshots where the relative changes are generated from. Thus, changing the subvolume flags from read-only to read-write will break the assumptions and may lead to unexpected changes in the resulting incremental stream.</p>
<p>A snapshot that was created by send/receive will be read-only, with different last change generation, and with set <i>received_uuid</i> which identifies the subvolume on the filesystem that produced the stream. The use case relies on matching data on both sides. Changing the subvolume to read-write after it has been received requires to reset the <i>received_uuid</i>. As this is a notable change and could potentially break the incremental send use case, performing it by btrfs property set &lt;#man-property-set&gt; requires force if that is really desired by user.</p>
<p><b>Note:</b></p> <p>The safety checks have been implemented in 5.14.2, any subvolumes previously received (with a valid <i>received_uuid</i>) and read-write status may exist and could still lead to problems with send/receive. You can use btrfs subvolume show to identify them. Flipping the flags to read-only and back to read-write will reset the <i>received_uuid</i> manually. There may exist a convenience tool in the future.</p><h2>NESTED SUBVOLUMES</h2>
<p>There are no restrictions for subvolume creation, so it's up to the user how to organize them, whether to have a flat layout (all subvolumes are direct descendants of the toplevel one), or nested.</p>
<p>What should be mentioned early is that a snapshotting is not recursive, so a subvolume or a snapshot is effectively a barrier and no files in the nested subvolumes appear in the snapshot. Instead, there's a stub subvolume, also sometimes called <i>empty subvolume</i>, with the same name as original subvolume and with inode number 2. This can be used intentionally but could be confusing in case of nested layouts.</p> 
<pre>$ btrfs subvolume create subvol1
$ btrfs subvolume create subvol1/subvol2
$ btrfs subvolume snapshot subvol1 snap1
$ find -ls
121093  0  drwxr-xr-x  1  user  users    24  Jul 30  12:34  .
   256  0  drwxr-xr-x  1  user  users    14  Jul 30  12:34  ./subvol1
   256  0  drwxr-xr-x  1  user  users     0  Jul 30  12:34  ./subvol1/subvol2
   257  0  -rw-r--r--  1  user  users     0  Jul 30  12:34  ./subvol1/subvol2/file
   256  0  drwxr-xr-x  1  user  users    14  Jul 30  12:34  ./snap1
     2  0  drwxr-xr-x  1  user  users     0  Jul 30  12:34  ./snap1/subvol2
</pre>
<p>The numbers in the first columns are inode numbers, 256 is for a regular subvolume (or snapshot), 2 is the <i>empty subvolume</i>. The snapshotted directory representing <i>subvol2</i> does not contain the <i>file</i>.</p>
<p><b>Note:</b></p> <p>The <i>empty subvolume</i> will not be sent (<a href="/docs/linux/man/8-btrfs-send/">btrfs-send</a>(8) &lt;&gt;) and thus will not be created on the receive side (<a href="/docs/linux/man/8-btrfs-receive/">btrfs-receive</a>(8) &lt;&gt;).</p><h3>Case study: system root layouts</h3>
<p>There are two ways how the system root directory and subvolume layout could be organized. The interesting use case for root is to allow rollbacks to previous version, as one atomic step. If the entire filesystem hierarchy starting in <b>/</b> is in one subvolume, taking snapshot will encompass all files. This is easy for the snapshotting part but has undesirable consequences for rollback. For example, log files would get rolled back too, or any data that are stored on the root filesystem but are not meant to be rolled back either (database files, VM images, ...).</p>
<p>Here we could utilize the snapshotting barrier mentioned above, making each directory that stores data to be preserved across rollbacks its own subvolume. This could be e.g. <b>/var</b>. Further more fine-grained partitioning could be done, e.g. adding separate subvolumes for <b>/var/log</b>, <b>/var/cache</b> etc.</p>
<p>The fact that there are separate subvolumes requires separate actions to take the snapshots (here, it gets disconnected from the system root snapshots). This needs to be taken care of by system tools, installers, together with selection of which directories are highly recommended to be separate subvolumes.</p> <h2>MOUNT OPTIONS</h2>
<p>Mount options are of two kinds, generic (that are handled by VFS layer) and specific, handled by the filesystem. The following list shows which are applicable to individual subvolume mounts, while there are more options that always affect the whole filesystem:</p> <ul> <li>Generic: noatime/relatime/..., nodev, nosuid, ro, rw, dirsync</li> <li>Filesystem-specific: compress, autodefrag, nodatacow, nodatasum</li>
</ul><p>Examples of whole filesystem options are e.g. <i>space_cache</i>, <i>rescue</i>, <i>device</i>, <i>skip_balance</i>, etc. The exceptional options are <i>subvol</i> and <i>subvolid</i> that are actually used for mounting a given subvolume and can be specified only once for the mount.</p>
<p>Subvolumes belong to a single filesystem and, as implemented now, all share the same specific mount options. Also, changes done by remount have immediate effect. This may change in the future.</p>
<p>Mounting a read-write snapshot as read-only is possible and will not change the <i>ro</i> property and flag of the subvolume.</p>
<p>The name of the mounted subvolume is stored in file <b>/proc/self/mountinfo</b> in the 4th column:</p> 
<pre>27 21 0:19 /subv1 /mnt rw,relatime - btrfs /dev/sda rw,space_cache
           ^^^^^^
</pre>
<h2>INODE NUMBERS</h2>
<p>A directory representing a subvolume has always inode number 256 (sometimes also called a root of the subvolume):</p> 
<pre>$ ls -lis
total 0
389111 0 drwxr-xr-x 1 user users 0 Jan 20 12:13 dir
389110 0 -rw-r--r-- 1 user users 0 Jan 20 12:13 file
   256 0 drwxr-xr-x 1 user users 0 Jan 20 12:13 snap1
   256 0 drwxr-xr-x 1 user users 0 Jan 20 12:13 subv1
</pre>
<p>If a subvolume is nested and then a snapshot is taken, then the cloned directory entry representing the subvolume becomes empty and the inode has number 2. All other files and directories in the target snapshot preserve their original inode numbers.</p>
<p><b>Note:</b></p> <p>Inode number is not a filesystem-wide unique identifier, some applications assume that. Please use the <i>subvolumeid:inodenumber</i> pair for that purpose. The subvolume id can be read by btrfs inspect-internal rootid &lt;#man-inspect-rootid&gt; or by the ioctl BTRFS_IOC_INO_LOOKUP &lt;#btrfs-ioc-ino-lookup&gt;.</p><h2>PERFORMANCE</h2>
<p>Subvolume creation needs to flush dirty data that belong to the subvolume and this step may take some time. Otherwise, once there's nothing else to do, the snapshot is instantaneous and only creates a new tree root copy in the metadata.</p>
<p>Snapshot deletion has two phases: first its directory is deleted and the subvolume is added to a queuing list, then the list is processed one by one and the data related to the subvolume get deleted. This is usually called <i>cleaning</i> and can take some time depending on the amount of shared blocks (can be a lot of metadata updates), and the number of currently queued deleted subvolumes.</p> <h2>SUBVOLUME AND SNAPSHOT</h2>
<p>A subvolume is a part of filesystem with its own independent file/directory hierarchy. Subvolumes can share file extents. A snapshot is also subvolume, but with a given initial content of the original subvolume.</p>
<p><b>Note:</b></p> <p>A subvolume in btrfs is not like an LVM logical volume, which is block-level snapshot while btrfs subvolumes are file extent-based.</p><p>A subvolume looks like a normal directory, with some additional operations described below. Subvolumes can be renamed or moved, nesting subvolumes is not restricted but has some implications regarding snapshotting.</p>
<p>A subvolume in btrfs can be accessed in two ways:</p> <ul> <li>like any other directory that is accessible to the user</li> <li>like a separately mounted filesystem (options <i>subvol</i> or <i>subvolid</i>)</li>
</ul><p>In the latter case the parent directory is not visible and accessible. This is similar to a bind mount, and in fact the subvolume mount does exactly that.</p>
<p>A freshly created filesystem is also a subvolume, called <i>top-level</i>, internally has an id 5. This subvolume cannot be removed or replaced by another subvolume. This is also the subvolume that will be mounted by default, unless the default subvolume has been changed (see subcommand set-default).</p>
<p>A snapshot is a subvolume like any other, with given initial content. By default, snapshots are created read-write. File modifications in a snapshot do not affect the files in the original subvolume.</p> <h2>SUBCOMMAND</h2> <dl> 
<dt><b>create [options] [&lt;dest&gt;/]&lt;name&gt; [[&lt;dest2&gt;/]&lt;name2&gt; ...]</b></dt> 
<dd>Create subvolume(s) at the destination(s). <p>If <i>dest</i> part of the path is not given, subvolume <i>name</i> will be created in the current directory.</p> <p>If multiple destinations are given, then the given options are applied to all subvolumes.</p> <p>If failure happens for any of the destinations, the command would still retry the remaining destinations, but would return 1 to indicate the failure (similar to what <b>mkdir</b> would do.</p> <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-i</b><i> &lt;qgroupid&gt;</i></dt> 
<dd>Add the newly created subvolume to a qgroup. This option can be given multiple times.</dd>
</dl>

<dl> 
<dt><b>-p|--parents</b></dt> 
<dd>Create any missing parent directories for each argument (like <b>mkdir -p</b>).</dd>
</dl>
<dl> 
<dt><b>delete [options] [&lt;subvolume&gt; [&lt;subvolume&gt;...]], delete -i|--subvolid &lt;subvolid&gt; &lt;path&gt;</b></dt> 
<dd>Delete the subvolume(s) from the filesystem. <p>If <i>subvolume</i> is not a subvolume, the command returns an error but continues if there are more arguments to process.</p> <p>If <i>--subvolid</i> is used, <i>path</i> must point to a btrfs filesystem. See btrfs subvolume list or btrfs inspect-internal rootid &lt;#man-inspect-rootid&gt; how to get the subvolume id.</p> <p>The corresponding directory is removed instantly but the data blocks are removed later in the background. The command returns immediately. See btrfs subvolume sync how to wait until the subvolume gets completely removed.</p> <p>The deletion does not involve a full transaction commit by default due to performance reasons. As a consequence, the subvolume may appear again after a crash. Use one of the <i>--commit</i> options to wait until the operation is safely stored on the device before the command returns.</p> <p>Deleting subvolume needs sufficient permissions, by default the owner cannot delete it unless it's enabled by a mount option <i>user_subvol_rm_allowed</i>, or deletion is run as root. The default subvolume (see btrfs subvolume set-default) cannot be deleted and returns error (EPERM) and this is logged to the system log. A subvolume that's currently involved in send (see <a href="/docs/linux/man/8-btrfs-send/">btrfs-send</a>(8) &lt;&gt;) also cannot be deleted until the send is finished. This is also logged in the system log.</p> <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-c|--commit-after</b></dt> 
<dd>wait for transaction commit at the end of the operation.</dd> 
<dt><b>-C|--commit-each</b></dt> 
<dd>wait for transaction commit after deleting each subvolume.</dd> 
<dt><b>-i|--subvolid &lt;subvolid&gt;</b></dt> 
<dd>subvolume id to be removed instead of the &lt;path&gt; that should point to the filesystem with the subvolume</dd> 
<dt><b>-R|--recursive</b></dt> 
<dd>delete subvolumes beneath each subvolume recursively <p>This requires either <i>CAP_SYS_ADMIN</i> or the filesystem must be mounted with <i>user_subvol_rm_allowed</i> mount option. In the unprivileged case, subvolumes which cannot be accessed are skipped. The deletion is not atomic.</p> </dd> 
<dt><b>-v|--verbose</b></dt> 
<dd>(deprecated) alias for global <i>-v</i> option</dd>
</dl>
<dl> 
<dt><b>find-new &lt;subvolume&gt; &lt;last_gen&gt;</b></dt> 
<dd>List the recently modified files in a subvolume, after <i>last_gen</i> generation.</dd> 
<dt><b>get-default &lt;path&gt;</b></dt> 
<dd>Get the default subvolume of the filesystem <i>path</i>. <p>The output format is similar to <b>subvolume list</b> command.</p> </dd>
</dl><dl> 
<dt><b>list [options] [-G [+|-]&lt;value&gt;] [-C [+|-]&lt;value&gt;] [--sort=rootid,gen,ogen,path] &lt;path&gt;</b></dt> 
<dd>List the subvolumes present in the filesystem <i>path</i>. <p>For every subvolume the following information is shown by default:</p> <p>ID <i>ID</i> gen <i>generation</i> top level <i>parent_ID</i> path <i>path</i></p> <p>where <i>ID</i> is subvolume's (root)id, <i>generation</i> is an internal counter which is updated every transaction, <i>parent_ID</i> is the same as the parent subvolume's id, and <i>path</i> is the relative path of the subvolume to the top level subvolume. The subvolume's ID may be used by the subvolume set-default command, or at mount time via the <i>subvolid=</i> option.</p> <p><b>Options</b></p> <p>Path filtering:</p> </dd>
</dl> <dl> 
<dt><b>-o</b></dt> 
<dd>Print only subvolumes below specified &lt;path&gt;. Note that this is not a recursive command, and won't show nested subvolumes under &lt;path&gt;.</dd> 
<dt><b>-a</b></dt> 
<dd>print all the subvolumes in the filesystem and distinguish between absolute and relative path with respect to the given <i>path</i>.</dd>
</dl>
<p>Field selection:</p> <dl> 
<dt><b>-p</b></dt> 
<dd>print the parent ID (<i>parent</i> here means the subvolume which contains this subvolume).</dd> 
<dt><b>-c</b></dt> 
<dd>print the ogeneration of the subvolume, aliases: ogen or origin generation.</dd> 
<dt><b>-g</b></dt> 
<dd>print the generation of the subvolume (default).</dd> 
<dt><b>-u</b></dt> 
<dd>print the UUID of the subvolume.</dd> 
<dt><b>-q</b></dt> 
<dd>print the parent UUID of the subvolume (<i>parent</i> here means subvolume of which this subvolume is a snapshot).</dd> 
<dt><b>-R</b></dt> 
<dd>print the UUID of the sent subvolume, where the subvolume is the result of a receive operation.</dd>
</dl>
<p>Type filtering:</p> <dl> 
<dt><b>-s</b></dt> 
<dd>only snapshot subvolumes in the filesystem will be listed.</dd> 
<dt><b>-r</b></dt> 
<dd>only readonly subvolumes in the filesystem will be listed.</dd> 
<dt><b>-d</b></dt> 
<dd>list deleted subvolumes that are not yet cleaned.</dd>
</dl>
<p>Other:</p> <dl> 
<dt><b>-t</b></dt> 
<dd>print the result as a table.</dd>
</dl>
<p>Sorting:</p>
<p>By default the subvolumes will be sorted by subvolume ID ascending.</p> <dl> 
<dt><b>-G [+|-]&lt;value&gt;</b></dt> 
<dd>list subvolumes in the filesystem that its generation is &gt;=, &lt;= or = value. '+' means &gt;= value, '-' means &lt;= value, If there is neither '+' nor '-', it means = value.</dd> 
<dt><b>-C [+|-]&lt;value&gt;</b></dt> 
<dd>list subvolumes in the filesystem that its ogeneration is &gt;=, &lt;= or = value. The usage is the same to <i>-G</i> option.</dd> 
<dt><b>--sort=rootid,gen,ogen,path</b></dt> 
<dd>list subvolumes in order by specified items. you can add <i>+</i> or <i>-</i> in front of each items, <i>+</i> means ascending, <i>-</i> means descending. The default is ascending. <p>for <i>--sort</i> you can combine some items together by <i>,</i>, just like <i>--sort=+ogen,-gen,path,rootid</i>.</p> </dd>
</dl>
<dl> 
<dt><b>set-default [&lt;subvolume&gt;|&lt;id&gt; &lt;path&gt;]</b></dt> 
<dd>Set the default subvolume for the (mounted) filesystem. <p>Set the default subvolume for the (mounted) filesystem at <i>path</i>. This will hide the top-level subvolume (i.e. the one mounted with <i>subvol=/</i> or <i>subvolid=5</i>). Takes action on next mount.</p> <p>There are two ways how to specify the subvolume, by <i>id</i> or by the <i>subvolume</i> path. The id can be obtained from btrfs subvolume list btrfs subvolume show or btrfs inspect-internal rootid &lt;#man-inspect-rootid&gt;.</p> </dd>
</dl><dl> 
<dt><b>show [options] &lt;path&gt;</b></dt> 
<dd>Show more information about a subvolume (UUIDs, generations, times, flags, related snapshots).</dd>
</dl> 
<pre>/mnt/btrfs/subvolume
        Name:                   subvolume
        UUID:                   5e076a14-4e42-254d-ac8e-55bebea982d1
        Parent UUID:            -
        Received UUID:          -
        Creation time:          2018-01-01 12:34:56 +0000
        Subvolume ID:           79
        Generation:             2844
        Gen at creation:        2844
        Parent ID:              5
        Top level ID:           5
        Flags:                  -
        Snapshot(s):
</pre>
<p><b>Options</b></p> <dl> 
<dt><b>-r|--rootid &lt;ID&gt;</b></dt> 
<dd>show details about subvolume with root <i>ID</i>, looked up in <i>path</i></dd> 
<dt><b>-u|--uuid UUID</b></dt> 
<dd>show details about subvolume with the given <i>UUID</i>, looked up in <i>path</i></dd>
</dl>
<dl> 
<dt><b>snapshot [-r] [-i &lt;qgroupid&gt;] &lt;source&gt; &lt;dest&gt;|[&lt;dest&gt;/]&lt;name&gt;</b></dt> 
<dd>Create a snapshot of the subvolume <i>source</i> with the name <i>name</i> in the <i>dest</i> directory. <p>If only <i>dest</i> is given, the subvolume will be named the basename of <i>source</i>. If <i>source</i> is not a subvolume, btrfs returns an error.</p> <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-r</b></dt> 
<dd>Make the new snapshot read only.</dd> 
<dt><b>-i</b><i> &lt;qgroupid&gt;</i></dt> 
<dd>Add the newly created subvolume to a qgroup. This option can be given multiple times.</dd>
</dl>
<dl> 
<dt><b>sync &lt;path&gt; [subvolid...]</b></dt> 
<dd>Wait until given subvolume(s) are completely removed from the filesystem after deletion. If no subvolume id is given, wait until all current deletion requests are completed, but do not wait for subvolumes deleted in the meantime. <p>If the filesystem status changes to read-only then the waiting is interrupted.</p> <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-s</b><i> &lt;N&gt;</i></dt> 
<dd>sleep N seconds between checks (default: 1)</dd>
</dl>
<h2>EXAMPLES</h2> <h3>Deleting a subvolume</h3>
<p>If we want to delete a subvolume called <i>foo</i> from a btrfs volume mounted at <b>/mnt/bar</b> we could run the following:</p> 
<pre>btrfs subvolume delete /mnt/bar/foo
</pre>
<h2>EXIT STATUS</h2>
<p><b>btrfs subvolume</b> returns a zero exit status if it succeeds. A non-zero value is returned in case of failure.</p> <h2>AVAILABILITY</h2>
<p><b>btrfs</b> is part of btrfs-progs. Please refer to the documentation at &lt;https://btrfs.readthedocs.io&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-btrfs-qgroup/">btrfs-qgroup</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-quota/">btrfs-quota</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-send/">btrfs-send</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-mount/">mount</a>(8) &lt;https://man7.org/linux/man-pages/man8/mount.8.html&gt;</p>
