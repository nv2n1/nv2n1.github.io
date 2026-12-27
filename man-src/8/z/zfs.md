---
title: "zfs(8)"
name: "zfs"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs/"
description: "zfs – configure ZFS datasets"
---

<p><code>zfs</code> – configure ZFS datasets</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>-?V</code></td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>version</code> [<code>-j</code>]</td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>subcommand</code> [<var>arguments</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>zfs</code> command configures ZFS datasets within a ZFS storage pool, as described in zpool(8). A dataset is identified by a unique path within the ZFS namespace:</p>

<p><var>pool</var>[<b>/</b><var>component</var>]<b>/</b><var>component</var></p>
<p>for example:</p>

<p><code>rpool/var/log</code></p>
<p>The maximum length of a dataset name is <b>ZFS_MAX_DATASET_NAME_LEN</b> - 1 ASCII characters (currently 255) satisfying <b>[A-Za-z_.:/ -]</b>. Additionally snapshots are allowed to contain a single <b>@</b> character, while bookmarks are allowed to contain a single <b>#</b> character. <b>/</b> is used as separator between components. The maximum amount of nesting allowed in a path is <b>zfs_max_dataset_nesting</b> levels deep. ZFS tunables (<b>zfs_*</b>) are explained in zfs(4).</p>
<p>A dataset can be one of the following:</p> <dl> 
<dt><b>file system</b></dt> 
<dd>Can be mounted within the standard system namespace and behaves like other file systems. While ZFS file systems are designed to be POSIX-compliant, known issues exist that prevent compliance in some cases. Applications that depend on standards conformance might fail due to non-standard behavior when checking file system free space.</dd> 
<dt><b>volume</b></dt> 
<dd>A logical volume exported as a raw or block device. This type of dataset should only be used when a block device is required. File systems are typically used in most environments.</dd> 
<dt><b>snapshot</b></dt> 
<dd>A read-only version of a file system or volume at a given point in time. It is specified as <var>filesystem</var>@<var>name</var> or <var>volume</var>@<var>name</var>.</dd> 
<dt><b>bookmark</b></dt> 
<dd>Much like a <b>snapshot</b>, but without the hold on on-disk data. It can be used as the source of a send (but not for a receive). It is specified as <var>filesystem</var>#<var>name</var> or <var>volume</var>#<var>name</var>.</dd>
</dl> <p>See zfsconcepts(7) for details.</p> <h3>Properties</h3>
<p>Properties are divided into two types: native properties and user-defined (or &quot;user&quot;) properties. Native properties either export internal statistics or control ZFS behavior. In addition, native properties are either editable or read-only. User properties have no effect on ZFS behavior, but you can use them to annotate datasets in a way that is meaningful in your environment. For more information about properties, see zfsprops(7).</p> <h3>Encryption</h3>
<p>Enabling the <b>encryption</b> feature allows for the creation of encrypted filesystems and volumes. ZFS will encrypt file and zvol data, file attributes, ACLs, permission bits, directory listings, FUID mappings, and <b>userused</b>/<b>groupused</b>/<b>projectused</b> data. For an overview of encryption, see zfs-load-key(8).</p> <h2>SUBCOMMANDS</h2>
<p>All subcommands that modify state are logged persistently to the pool in their original form.</p>
<dl> 
<dt><code>zfs</code> <code>-</code>?</dt> 
<dd>Displays a help message.</dd> 
<dt><code>zfs</code> <code>-V</code>, <code>--version</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>zfs</code> <code>version</code> [<code>-j</code>]</dt> 
<dd>Displays the software version of the <code>zfs</code> userland utility and the zfs kernel module. Use <code>-j</code> option to output in JSON format.</dd>
</dl> <h3>Dataset Management</h3>
<dl> 
<dt>zfs-list(8)</dt> 
<dd>Lists the property information for the given datasets in tabular form.</dd> 
<dt>zfs-create(8)</dt> 
<dd>Creates a new ZFS file system or volume.</dd> 
<dt>zfs-destroy(8)</dt> 
<dd>Destroys the given dataset(s), snapshot(s), or bookmark.</dd> 
<dt>zfs-rename(8)</dt> 
<dd>Renames the given dataset (filesystem or snapshot).</dd> 
<dt>zfs-upgrade(8)</dt> 
<dd>Manage upgrading the on-disk version of filesystems.</dd>
</dl> <h3>Snapshots</h3>
<dl> 
<dt>zfs-snapshot(8)</dt> 
<dd>Creates snapshots with the given names.</dd> 
<dt>zfs-rollback(8)</dt> 
<dd>Roll back the given dataset to a previous snapshot.</dd> 
<dt>zfs-hold(8)/zfs-release(8)</dt> 
<dd>Add or remove a hold reference to the specified snapshot or snapshots. If a hold exists on a snapshot, attempts to destroy that snapshot by using the <code>zfs</code> <code>destroy</code> command return <b>EBUSY</b>.</dd> 
<dt>zfs-diff(8)</dt> 
<dd>Display the difference between a snapshot of a given filesystem and another snapshot of that filesystem from a later time or the current contents of the filesystem.</dd>
</dl> <h3>Clones</h3>
<dl> 
<dt>zfs-clone(8)</dt> 
<dd>Creates a clone of the given snapshot.</dd> 
<dt>zfs-promote(8)</dt> 
<dd>Promotes a clone file system to no longer be dependent on its &quot;origin&quot; snapshot.</dd>
</dl> <h3>Send &amp; Receive</h3>
<dl> 
<dt>zfs-send(8)</dt> 
<dd>Generate a send stream, which may be of a filesystem, and may be incremental from a bookmark.</dd> 
<dt>zfs-receive(8)</dt> 
<dd>Creates a snapshot whose contents are as specified in the stream provided on standard input. If a full stream is received, then a new file system is created as well. Streams are created using the zfs-send(8) subcommand, which by default creates a full stream.</dd> 
<dt>zfs-bookmark(8)</dt> 
<dd>Creates a new bookmark of the given snapshot or bookmark. Bookmarks mark the point in time when the snapshot was created, and can be used as the incremental source for a <code>zfs</code> <code>send</code> command.</dd> 
<dt>zfs-redact(8)</dt> 
<dd>Generate a new redaction bookmark. This feature can be used to allow clones of a filesystem to be made available on a remote system, in the case where their parent need not (or needs to not) be usable.</dd>
</dl> <h3>Properties</h3>
<dl> 
<dt>zfs-get(8)</dt> 
<dd>Displays properties for the given datasets.</dd> 
<dt>zfs-set(8)</dt> 
<dd>Sets the property or list of properties to the given value(s) for each dataset.</dd> 
<dt>zfs-inherit(8)</dt> 
<dd>Clears the specified property, causing it to be inherited from an ancestor, restored to default if no ancestor has the property set, or with the <code>-S</code> option reverted to the received value if one exists.</dd>
</dl> <h3>Quotas</h3>
<dl> 
<dt>zfs-userspace(8)/zfs-groupspace(8)/zfs-projectspace(8)</dt> 
<dd>Displays space consumed by, and quotas on, each user, group, or project in the specified filesystem or snapshot.</dd> 
<dt>zfs-project(8)</dt> 
<dd>List, set, or clear project ID and/or inherit flag on the files or directories.</dd>
</dl> <h3>Mountpoints</h3>
<dl> 
<dt>zfs-mount(8)</dt> 
<dd>Displays all ZFS file systems currently mounted, or mount ZFS filesystem on a path described by its <b>mountpoint</b> property.</dd> 
<dt>zfs-unmount(8)</dt> 
<dd>Unmounts currently mounted ZFS file systems.</dd>
</dl> <h3>Shares</h3>
<dl> 
<dt>zfs-share(8)</dt> 
<dd>Shares available ZFS file systems.</dd> 
<dt>zfs-unshare(8)</dt> 
<dd>Unshares currently shared ZFS file systems.</dd>
</dl> <h3>Delegated Administration</h3>
<dl> 
<dt>zfs-allow(8)</dt> 
<dd>Delegate permissions on the specified filesystem or volume.</dd> 
<dt>zfs-unallow(8)</dt> 
<dd>Remove delegated permissions on the specified filesystem or volume.</dd>
</dl> <h3>Encryption</h3>
<dl> 
<dt>zfs-change-key(8)</dt> 
<dd>Add or change an encryption key on the specified dataset.</dd> 
<dt>zfs-load-key(8)</dt> 
<dd>Load the key for the specified encrypted dataset, enabling access.</dd> 
<dt>zfs-unload-key(8)</dt> 
<dd>Unload a key for the specified dataset, removing the ability to access the dataset.</dd>
</dl> <h3>Channel Programs</h3>
<dl> 
<dt>zfs-program(8)</dt> 
<dd>Execute ZFS administrative operations programmatically via a Lua script-language channel program.</dd>
</dl> <h3>Data rewrite</h3>
<dl> 
<dt>zfs-rewrite(8)</dt> 
<dd>Rewrite specified files without modification.</dd>
</dl> <h3>Jails</h3>
<dl> 
<dt>zfs-jail(8)</dt> 
<dd>Attaches a filesystem to a jail.</dd> 
<dt>zfs-unjail(8)</dt> 
<dd>Detaches a filesystem from a jail.</dd>
</dl> <h3>Waiting</h3>
<dl> 
<dt>zfs-wait(8)</dt> 
<dd>Wait for background activity in a filesystem to complete.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>zfs</code> utility exits <b>0</b> on success, <b>1</b> if an error occurs, and <b>2</b> if invalid command line options were specified.</p> <h2>EXAMPLES</h2> <h3>Example 1: Creating a ZFS File System Hierarchy</h3>
<p>The following commands create a file system named <var>pool/home</var> and a file system named <var>pool/home/bob</var>. The mount point /export/home is set for the parent file system, and is automatically inherited by the child file system.</p>
<p><code># <code>zfs</code> <code>create</code> <var>pool/home</var></code></p>
<p><code># <code>zfs</code> <code>set</code> <b>mountpoint</b>=<var>/export/home pool/home</var></code></p>
<p><code># <code>zfs</code> <code>create</code> <var>pool/home/bob</var></code></p> <h3>Example 2: Creating a ZFS Snapshot</h3>
<p>The following command creates a snapshot named <var>yesterday</var>. This snapshot is mounted on demand in the .zfs/snapshot directory at the root of the <var>pool/home/bob</var> file system.</p>
<p><code># <code>zfs</code> <code>snapshot</code> <var>pool/home/bob</var>@<var>yesterday</var></code></p> <h3>Example 3: Creating and Destroying Multiple Snapshots</h3>
<p>The following command creates snapshots named <var>yesterday</var> of <var>pool/home</var> and all of its descendent file systems. Each snapshot is mounted on demand in the .zfs/snapshot directory at the root of its file system. The second command destroys the newly created snapshots.</p>
<p><code># <code>zfs</code> <code>snapshot</code> <code>-r</code> <var>pool/home</var>@<var>yesterday</var></code></p>
<p><code># <code>zfs</code> <code>destroy</code> <code>-r</code> <var>pool/home</var>@<var>yesterday</var></code></p> <h3>Example 4: Disabling and Enabling File System Compression</h3>
<p>The following command disables the <b>compression</b> property for all file systems under <var>pool/home</var>. The next command explicitly enables <b>compression</b> for <var>pool/home/anne</var>.</p>
<p><code># <code>zfs</code> <code>set</code> <b>compression</b>=<b>off</b> <var>pool/home</var></code></p>
<p><code># <code>zfs</code> <code>set</code> <b>compression</b>=<b>on</b> <var>pool/home/anne</var></code></p> <h3>Example 5: Listing ZFS Datasets</h3>
<p>The following command lists all active file systems and volumes in the system. Snapshots are displayed if <b>listsnaps</b>=<b>on</b>. The default is <b>off</b>. See zpoolprops(7) for more information on pool properties.</p> <pre># <code>zfs</code> <code>list</code>
NAME                      USED  AVAIL  REFER  MOUNTPOINT
pool                      450K   457G    18K  /pool
pool/home                 315K   457G    21K  /export/home
pool/home/anne             18K   457G    18K  /export/home/anne
pool/home/bob             276K   457G   276K  /export/home/bob</pre> <h3>Example 6: Setting a Quota on a ZFS File System</h3>
<p>The following command sets a quota of 50 Gbytes for <var>pool/home/bob</var>:</p>
<p><code># <code>zfs</code> <code>set</code> <b>quota</b>=<var>50G pool/home/bob</var></code></p> <h3>Example 7: Listing ZFS Properties</h3>
<p>The following command lists all properties for <var>pool/home/bob</var>:</p> <pre># <code>zfs</code> <code>get</code> <b>all</b> <var>pool/home/bob</var>
NAME           PROPERTY              VALUE                  SOURCE
pool/home/bob  type                  filesystem             -
pool/home/bob  creation              Tue Jul 21 15:53 2009  -
pool/home/bob  used                  21K                    -
pool/home/bob  available             20.0G                  -
pool/home/bob  referenced            21K                    -
pool/home/bob  compressratio         1.00x                  -
pool/home/bob  mounted               yes                    -
pool/home/bob  quota                 20G                    local
pool/home/bob  reservation           none                   default
pool/home/bob  recordsize            128K                   default
pool/home/bob  mountpoint            /pool/home/bob         default
pool/home/bob  sharenfs              off                    default
pool/home/bob  checksum              on                     default
pool/home/bob  compression           on                     local
pool/home/bob  atime                 on                     default
pool/home/bob  devices               on                     default
pool/home/bob  exec                  on                     default
pool/home/bob  setuid                on                     default
pool/home/bob  readonly              off                    default
pool/home/bob  zoned                 off                    default
pool/home/bob  snapdir               hidden                 default
pool/home/bob  acltype               off                    default
pool/home/bob  aclmode               discard                default
pool/home/bob  aclinherit            restricted             default
pool/home/bob  canmount              on                     default
pool/home/bob  xattr                 on                     default
pool/home/bob  copies                1                      default
pool/home/bob  version               4                      -
pool/home/bob  utf8only              off                    -
pool/home/bob  normalization         none                   -
pool/home/bob  casesensitivity       sensitive              -
pool/home/bob  vscan                 off                    default
pool/home/bob  nbmand                off                    default
pool/home/bob  sharesmb              off                    default
pool/home/bob  refquota              none                   default
pool/home/bob  refreservation        none                   default
pool/home/bob  primarycache          all                    default
pool/home/bob  secondarycache        all                    default
pool/home/bob  usedbysnapshots       0                      -
pool/home/bob  usedbydataset         21K                    -
pool/home/bob  usedbychildren        0                      -
pool/home/bob  usedbyrefreservation  0                      -</pre> <p>The following command gets a single property value:</p> <pre># <code>zfs</code> <code>get</code> <code>-H</code> <code>-o</code> <b>value compression</b> <var>pool/home/bob</var>
on</pre> <p>The following command lists all properties with local settings for <var>pool/home/bob</var>:</p> <pre># <code>zfs</code> <code>get</code> <code>-r</code> <code>-s</code> <b>local</b> <code>-o</code> <b>name</b>,<b>property</b>,<b>value all</b> <var>pool/home/bob</var>
NAME           PROPERTY              VALUE
pool/home/bob  quota                 20G
pool/home/bob  compression           on</pre> <h3>Example 8: Rolling Back a ZFS File System</h3>
<p>The following command reverts the contents of <var>pool/home/anne</var> to the snapshot named <var>yesterday</var>, deleting all intermediate snapshots:</p>
<p><code># <code>zfs</code> <code>rollback</code> <code>-r</code> <var>pool/home/anne</var>@<var>yesterday</var></code></p> <h3>Example 9: Creating a ZFS Clone</h3>
<p>The following command creates a writable file system whose initial contents are the same as <var>pool/home/bob@yesterday</var>.</p>
<p><code># <code>zfs</code> <code>clone</code> <var>pool/home/bob@yesterday pool/clone</var></code></p> <h3>Example 10: Promoting a ZFS Clone</h3>
<p>The following commands illustrate how to test out changes to a file system, and then replace the original file system with the changed one, using clones, clone promotion, and renaming:</p> <pre># <code>zfs</code> <code>create</code> <var>pool/project/production</var>
  populate /pool/project/production with data
# <code>zfs</code> <code>snapshot</code> <var>pool/project/production</var>@<var>today</var>
# <code>zfs</code> <code>clone</code> <var>pool/project/production@today pool/project/beta</var>
  make changes to /pool/project/beta and test them
# <code>zfs</code> <code>promote</code> <var>pool/project/beta</var>
# <code>zfs</code> <code>rename</code> <var>pool/project/production pool/project/legacy</var>
# <code>zfs</code> <code>rename</code> <var>pool/project/beta pool/project/production</var>
  once the legacy version is no longer needed, it can be destroyed
# <code>zfs</code> <code>destroy</code> <var>pool/project/legacy</var></pre> <h3>Example 11: Inheriting ZFS Properties</h3>
<p>The following command causes <var>pool/home/bob</var> and <var>pool/home/anne</var> to inherit the <b>checksum</b> property from their parent.</p>
<p><code># <code>zfs</code> <code>inherit</code> <b>checksum</b> <var>pool/home/bob pool/home/anne</var></code></p> <h3>Example 12: Remotely Replicating ZFS Data</h3>
<p>The following commands send a full stream and then an incremental stream to a remote machine, restoring them into <i>poolB/received/fs@a</i> and <i>poolB/received/fs@b</i>, respectively. <i>poolB</i> must contain the file system <i>poolB/received</i>, and must not initially contain <i>poolB/received/fs</i>.</p> <pre># <code>zfs</code> <code>send</code> <var>pool/fs@a</var> |
    <code>ssh</code> <var>host</var> <code>zfs</code> <code>receive</code> <var>poolB/received/fs</var>@<var>a</var>
# <code>zfs</code> <code>send</code> <code>-i</code> <var>a pool/fs@b</var> |
    <code>ssh</code> <var>host</var> <code>zfs</code> <code>receive</code> <var>poolB/received/fs</var></pre> <h3>Example 13: Using the <code>zfs</code> <code>receive</code> <code>-d</code> Option</h3>
<p>The following command sends a full stream of <var>poolA/fsA/fsB@snap</var> to a remote machine, receiving it into <var>poolB/received/fsA/fsB@snap</var>. The <var>fsA/fsB@snap</var> portion of the received snapshot's name is determined from the name of the sent snapshot. <var>poolB</var> must contain the file system <var>poolB/received</var>. If <var>poolB/received/fsA</var> does not exist, it is created as an empty file system.</p> <pre># <code>zfs</code> <code>send</code> <var>poolA/fsA/fsB@snap</var> |
    <code>ssh</code> <var>host</var> <code>zfs</code> <code>receive</code> <code>-d</code> <var>poolB/received</var></pre> <h3>Example 14: Setting User Properties</h3>
<p>The following example sets the user-defined <var>com.example</var>:<var>department</var> property for a dataset:</p>
<p><code># <code>zfs</code> <code>set</code> <var>com.example</var>:<var>department</var>=<var>12345 tank/accounting</var></code></p> <h3>Example 15: Performing a Rolling Snapshot</h3>
<p>The following example shows how to maintain a history of snapshots with a consistent naming scheme. To keep a week's worth of snapshots, the user destroys the oldest snapshot, renames the remaining snapshots, and then creates a new snapshot, as follows:</p> <pre># <code>zfs</code> <code>destroy</code> <code>-r</code> <var>pool/users@7daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@6daysago</var> @<var>7daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@5daysago</var> @<var>6daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@4daysago</var> @<var>5daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@3daysago</var> @<var>4daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@2daysago</var> @<var>3daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@yesterday</var> @<var>2daysago</var>
# <code>zfs</code> <code>rename</code> <code>-r</code> <var>pool/users@today</var> @<var>yesterday</var>
# <code>zfs</code> <code>snapshot</code> <code>-r</code> <var>pool/users</var>@<var>today</var></pre> <h3>Example 16: Setting sharenfs Property Options on a ZFS File System</h3>
<p>The following commands show how to set <b>sharenfs</b> property options to enable read-write access for a set of IP addresses and to enable root access for system &quot;neo&quot; on the <var>tank/home</var> file system:</p>
<p><code># <code>zfs</code> <code>set</code> <b>sharenfs</b>='<var>rw</var>=@123.123.0.0/16:[::1],root=<var>neo</var>' tank/home</code></p>
<p>If you are using DNS for host name resolution, specify the fully-qualified hostname.</p> <h3>Example 17: Delegating ZFS Administration Permissions on a ZFS Dataset</h3>
<p>The following example shows how to set permissions so that user <var>cindys</var> can create, destroy, mount, and take snapshots on <var>tank/cindys</var>. The permissions on <var>tank/cindys</var> are also displayed.</p> <pre># <code>zfs</code> <code>allow</code> <b>cindys create</b>,<b>destroy</b>,<b>mount</b>,<b>snapshot</b> <var>tank/cindys</var>
# <code>zfs</code> <code>allow</code> <var>tank/cindys</var>
---- Permissions on tank/cindys --------------------------------------
Local+Descendent permissions:
        user cindys create,destroy,mount,snapshot</pre> <p>Because the <var>tank/cindys</var> mount point permission is set to 755 by default, user <var>cindys</var> will be unable to mount file systems under <var>tank/cindys</var>. Add an ACE similar to the following syntax to provide mount point access:</p>
<p><code># <code>chmod</code> A+user:<var>cindys</var>:add_subdirectory:allow <var>/tank/cindys</var></code></p> <h3>Example 18: Delegating Create Time Permissions on a ZFS Dataset</h3>
<p>The following example shows how to grant anyone in the group <var>staff</var> to create file systems in <var>tank/users</var>. This syntax also allows staff members to destroy their own file systems, but not destroy anyone else's file system. The permissions on <var>tank/users</var> are also displayed.</p> <pre># <code>zfs</code> <code>allow</code> <var>staff</var> <b>create</b>,<b>mount</b> <var>tank/users</var>
# <code>zfs</code> <code>allow</code> <code>-c</code> <b>destroy</b> <var>tank/users</var>
# <code>zfs</code> <code>allow</code> <var>tank/users</var>
---- Permissions on tank/users ---------------------------------------
Permission sets:
        destroy
Local+Descendent permissions:
        group staff create,mount</pre> <h3>Example 19: Defining and Granting a Permission Set on a ZFS Dataset</h3>
<p>The following example shows how to define and grant a permission set on the <var>tank/users</var> file system. The permissions on <var>tank/users</var> are also displayed.</p> <pre># <code>zfs</code> <code>allow</code> <code>-s</code> @<var>pset</var> <b>create</b>,<b>destroy</b>,<b>snapshot</b>,<b>mount</b> <var>tank/users</var>
# <code>zfs</code> <code>allow staff</code> @<var>pset tank/users</var>
# <code>zfs</code> <code>allow</code> <var>tank/users</var>
---- Permissions on tank/users ---------------------------------------
Permission sets:
        @pset create,destroy,mount,snapshot
Local+Descendent permissions:
        group staff @pset</pre> <h3>Example 20: Delegating Property Permissions on a ZFS Dataset</h3>
<p>The following example shows to grant the ability to set quotas and reservations on the <var>users/home</var> file system. The permissions on <var>users/home</var> are also displayed.</p> <pre># <code>zfs</code> <code>allow</code> <var>cindys</var> <b>quota</b>,<b>reservation</b> <var>users/home</var>
# <code>zfs</code> <code>allow</code> <var>users/home</var>
---- Permissions on users/home ---------------------------------------
Local+Descendent permissions:
        user cindys quota,reservation
cindys% zfs set quota=10G users/home/marks
cindys% zfs get quota users/home/marks
NAME              PROPERTY  VALUE  SOURCE
users/home/marks  quota     10G    local</pre> <h3>Example 21: Removing ZFS Delegated Permissions on a ZFS Dataset</h3>
<p>The following example shows how to remove the snapshot permission from the <var>staff</var> group on the <b>tank/users</b> file system. The permissions on <b>tank/users</b> are also displayed.</p> <pre># <code>zfs</code> <code>unallow</code> <var>staff</var> <b>snapshot</b> <var>tank/users</var>
# <code>zfs</code> <code>allow</code> <var>tank/users</var>
---- Permissions on tank/users ---------------------------------------
Permission sets:
        @pset create,destroy,mount,snapshot
Local+Descendent permissions:
        group staff @pset</pre> <h3>Example 22: Showing the differences between a snapshot and a ZFS Dataset</h3>
<p>The following example shows how to see what has changed between a prior snapshot of a ZFS dataset and its current state. The <code>-F</code> option is used to indicate type information for the files affected.</p> <pre># <code>zfs</code> <code>diff</code> <code>-F</code> <var>tank/test@before tank/test</var>
M       /       /tank/test/
M       F       /tank/test/linked      (+1)
R       F       /tank/test/oldname -&gt; /tank/test/newname
-       F       /tank/test/deleted
+       F       /tank/test/created
M       F       /tank/test/modified</pre> <h3>Example 23: Creating a bookmark</h3>
<p>The following example creates a bookmark to a snapshot. This bookmark can then be used instead of a snapshot in send streams.</p>
<p><code># <code>zfs</code> <code>bookmark</code> <var>rpool</var>@<var>snapshot rpool</var>#<var>bookmark</var></code></p> <h3>Example 24: Setting <a href="#sharesmb"><b>sharesmb</b> Property Options on a ZFS File System</a></h3>
<p>The following example show how to share SMB filesystem through ZFS. Note that a user and their password must be given.</p>
<p><code># <code>smbmount</code> <var>//127.0.0.1/share_tmp /mnt/tmp</var> <code>-o</code> user=workgroup/turbo,password=obrut,uid=1000</code></p>
<p>Minimal /etc/samba/smb.conf configuration is required, as follows.</p>
<p>Samba will need to bind to the loopback interface for the ZFS utilities to communicate with Samba. This is the default behavior for most Linux distributions.</p>
<p>Samba must be able to authenticate a user. This can be done in a number of ways (<a href="/docs/linux/man/5-passwd/">passwd</a>(5), LDAP, <a href="/docs/linux/man/5-smbpasswd/">smbpasswd</a>(5), &amp;c.). How to do this is outside the scope of this document – refer to <a href="/docs/linux/man/5-smb-conf/">smb.conf</a>(5) for more information.</p>
<p>See the USERSHARES section for all configuration options, in case you need to modify any options of the share afterwards. Do note that any changes done with the <a href="/docs/linux/man/8-net/">net</a>(8) command will be undone if the share is ever unshared (like via a reboot).</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>ZFS_COLOR</b></dt> 
<dd>Use ANSI color in <code>zfs</code> <code>diff</code> and <code>zfs</code> <code>list</code> output.</dd> 
<dt><b>ZFS_MOUNT_HELPER</b></dt> 
<dd>Cause <code>zfs</code> <code>mount</code> to use <a href="/docs/linux/man/8-mount/">mount</a>(8) to mount ZFS datasets. This option is provided for backwards compatibility with older ZFS versions.</dd> 
<dt><b>ZFS_SET_PIPE_MAX</b></dt> 
<dd>Tells <code>zfs</code> to set the maximum pipe size for sends/receives. Disabled by default on Linux due to an unfixed deadlock in Linux's pipe size handling code.</dd> 
<dt><b>ZFS_MODULE_TIMEOUT</b></dt> 
<dd>Time, in seconds, to wait for /dev/zfs to appear. Defaults to <b>10</b>, max <b>600</b> (10 minutes). If &lt;<b>0</b>, wait forever; if <b>0</b>, don't wait.</dd>
</dl> <h2>INTERFACE STABILITY</h2>
<p><b>Committed</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-attr/">attr</a>(1), <a href="/docs/linux/man/1-gzip/">gzip</a>(1), <a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/2-chmod/">chmod</a>(2), <a href="/docs/linux/man/2-fsync/">fsync</a>(2), <a href="/docs/linux/man/2-stat/">stat</a>(2), <a href="/docs/linux/man/2-write/">write</a>(2), <a href="/docs/linux/man/5-acl/">acl</a>(5), attributes(5), <a href="/docs/linux/man/5-exports/">exports</a>(5), zfsconcepts(7), zfsprops(7), <a href="/docs/linux/man/8-exportfs/">exportfs</a>(8), <a href="/docs/linux/man/8-mount/">mount</a>(8), <a href="/docs/linux/man/8-net/">net</a>(8), <a href="/docs/linux/man/8-selinux/">selinux</a>(8), zfs-allow(8), zfs-bookmark(8), zfs-change-key(8), zfs-clone(8), zfs-create(8), zfs-destroy(8), zfs-diff(8), zfs-get(8), zfs-groupspace(8), zfs-hold(8), zfs-inherit(8), zfs-jail(8), zfs-list(8), zfs-load-key(8), zfs-mount(8), zfs-program(8), zfs-project(8), zfs-projectspace(8), zfs-promote(8), zfs-receive(8), zfs-redact(8), zfs-release(8), zfs-rename(8), zfs-rollback(8), zfs-send(8), zfs-set(8), zfs-share(8), zfs-snapshot(8), zfs-unallow(8), zfs-unjail(8), zfs-unload-key(8), zfs-unmount(8), zfs-unshare(8), zfs-upgrade(8), zfs-userspace(8), zfs-wait(8), zpool(8)</p>
