---
title: "mkfs.lustre(8)"
name: "mkfs-lustre"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mkfs-lustre/"
description: "mkfs.lustre – format a disk for a Lustre service"
---

<p>mkfs.lustre – format a disk for a Lustre service</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mkfs.lustre</code></td> <td>{<b>--ost</b>|<b>--mdt</b>|<b>--mgs</b>} <b>--fsname=</b><i>NAME</i> [<i>OPTIONS</i>] <i>DEVICE</i></td> </tr>
</table><table> <tr> <td><code>mkfs.lustre</code></td> <td>{<b>--ost</b>|<b>--mdt</b>|<b>--mgs</b>} <b>--backfstype=zfs</b> <b>--fsname=</b><i>NAME</i> [<i>OPTIONS</i>] <i>POOL_NAME</i>/<i>DATASET_NAME</i> [<i>ZPOOL_SPECIFICATION</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>mkfs.lustre</b> is used to format a disk device for use as part of a Lustre filesystem. After formatting, a disk can be mounted with <b>mount -t lustre ...</b> to start the Lustre service defined by this command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--ost</b></dt> 
<dd>object storage target</dd> 
<dt><b>--mdt</b></dt> 
<dd>metadata storage target</dd> 
<dt><b>--mgs</b></dt> 
<dd>configuration management service, one per site or filesystem. This service can be combined with one <b>--mdt</b> service by specifying both types.</dd> 
<dt><b>--backfstype=</b><i>FSTYPE</i></dt> 
<dd>Force a particular format for the backing fs (ldiskfs, zfs).</dd> 
<dt><i>ZPOOL_SPECIFICATION</i></dt> 
<dd>Specify the zpool specifications with the following form: <br/> [[<i>VDEV_TYPE</i>]<i> DEVICE </i>[DEVICE<i> ...] [</i>VDEV_TYPE<i>] ...]</i></dd> 
<dt><i>VDEV_TYPE</i></dt> 
<dd>Can be one of the following: <br/> {<b>mirror</b>,<b>raidz</b>,<b>raidz2</b>,<b>raidz3</b>,<b>cache</b>}</dd> 
<dt><i>DEVICE</i></dt> 
<dd>The linux block device.</dd>
<dd>If no vdev_type is given, then the devices are used in a round-robin (striped) manner. See <b><a href="/docs/linux/man/8-zpool/">zpool</a></b>(8) for more details.</dd></dl>
<dl> 
<dt><b>--comment=</b><i>COMMENT</i></dt> 
<dd>Set user comment about this disk, ignored by Lustre.</dd> 
<dt><b>--device-size=</b><i>KB</i></dt> 
<dd>Set device size for loop devices</dd> 
<dt><b>--dryrun</b></dt> 
<dd>Only print what would be done; does not affect the disk</dd> 
<dt><b>--failnode=</b><i>NID</i><b>,...</b></dt> 
<dd>Set the NID(s) of a failover partner. This option can be repeated as desired. Cannot be used with --servicenode.</dd> 
<dt><b>--servicenode=</b><i>NID,...</i></dt> 
<dd>Set the NID(s) of all service partner. This option treats all nodes as equal service nodes. Cannot be used with <b>--failnode</b>.</dd> 
<dt><b>--fsname=</b><i>FILESYSTEM_NAME</i></dt> 
<dd>The Lustre filesystem this target will be part of. Valid <i>filesystem_name</i>s are between 1 and 8 characters long and must only use upper- and lower-case English letters, numbers, and '-', or '_' (regexp [-_a-zA-Z0-9]). All targets in a single filesystem must specify the same <i>filesystem_name</i>, and it must be unique between all filesystems mounted by a single client at one time. Using &quot;lustre&quot; as the filesystem name is discouraged, to avoid future problems if a client needs to mount two such filesystems, and to reduce confusion for administrators/users between &quot;lustre&quot; as the <i>filesystem_name</i> and &quot;lustre&quot; as the literal string that must be used in places for the <b>filesystem_type</b>. The <b>--fsname</b> option is not valid for the MGS, since it may be used for multiple filesystems.</dd> 
<dt><b>--index=</b><i>INDEX</i></dt> 
<dd>Specify a particular OST or MDT index. Required for all targets other than the MGS, and must be unique for all targets in the same filesystem. Typically sequential values starting from 0 are used. The index parameter may either be a decimal number, or a hexadecimal number starting with '0x'.</dd> 
<dt><b>--mkfsoptions=</b><i>OPTS</i></dt> 
<dd>Additional formatting options passed through to the backing filesystem. For example, options for <b>mke2fs</b> or <b>zpool</b> could be set here.</dd> 
<dt><b>--mountfsoptions=</b><i>OPTS</i></dt> 
<dd>Set persistent mount options that will be used when mounting Lustre targets. WARNING: unlike earlier versions of <b>mkfs.lustre</b>, this version completely replaces the default mount options with those specified on the command line, issuing a warning on stderr if any of the default mount options are omitted. The defaults for <i>LDISKFS</i> are:</dd> 
<dt><b>OST:</b></dt> 
<dd><i>errors=remount-ro,mballoc,extents</i></dd> 
<dt><b>MGS/MDT:</b></dt> 
<dd><i>errors=remount-ro,user_xattr</i></dd>
</dl>
<p><b>DO NOT</b> alter the default mount options unless you know what you are doing.</p>
<dl> 
<dt><b>--backfs-mount-opts=</b><i>OPTS</i></dt> 
<dd>Use these options for mounting backing fs while mkfs.lustre is working.</dd> 
<dt><b>--network=</b><i>NET,...</i></dt> 
<dd>Network(s) to restrict this OST/MDT to. This option can be repeated as desired.</dd> 
<dt><b>--skipmmp</b></dt> 
<dd>Disable Multi-Mount Protection (MMP) feature when failover nodes are configured. By default, MMP is automatically enabled when <b>--failnode</b> or <b>--servicenode</b> is specified to prevent simultaneous mounts. Use this option only if you have alternative mount protection mechanisms in place, and improper use may lead to filesystem corruption.</dd> 
<dt><b>--mgsnode=</b><i>NID,...</i></dt> 
<dd>Set the NID(s) of the MGS node, required for all targets other than the MGS.</dd> 
<dt><b>--param</b><i> KEY</i><b>=</b><i>VALUE</i></dt> 
<dd>Set permanent parameter <i>KEY</i> to value <i>VALUE</i>. This option can be repeated as desired. Typical options might include:</dd>
</dl>
<p><i>--param sys.timeout=40</i></p><p>System obd timeout</p><p><i>--param lov.stripesize=2M</i></p><p>Default stripe size</p><p><i>--param lov.stripecount=2</i></p><p>Default stripe count</p><p><i>--param failover.mode=failout</i></p><p>Return errors instead of waiting for recovery</p> <dl> 
<dt><b>--quiet</b></dt> 
<dd>Print less information.</dd> 
<dt><b>--reformat</b></dt> 
<dd>Reformat an existing Lustre disk as a new target</dd> 
<dt><b>--replace</b></dt> 
<dd>Used to initialize a target with the same <b>--index</b> as a previously used target if the old target was permanently lost for some reason (e.g. multiple disk failure or massive corruption). This avoids having the target try to register as a new target with the MGS.</dd> 
<dt><b>--stripe-count-hint=</b><i>STRIPES</i></dt> 
<dd>Specify the expected common number of stripes on a file so that the MDT inode size can be optimized for the typical use case.</dd> 
<dt><b>--force-nohostid</b></dt> 
<dd>Ignore unset hostid for ZFS import protection. To set hostid either set spl_hostid parameter for spl.ko or set /etc/hostid, see <a href="/docs/linux/man/8-zgenhostid/">zgenhostid</a>(8). To populate the spl_hostid parameter, spl.ko must be (re)loaded after /etc/hostid is created.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print more information.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Output build version of the mkfs.lustre utility.</dd>
</dl> <h3>NID</h3>
<p>A Lustre network identifier (NID) is used to uniquely identify a Lustre network endpoint by node ID and network type. The format of the NID is: <i>network_id@network_type</i>. If a node has multiple network interfaces, it may have multiple NIDs, which must all be identified so other nodes can choose the NID that is appropriate for their network interfaces. Typically, NIDs are specified in a list delimited by commas (,). However, when failover nodes are specified, the NIDs are delimited by a colon (:) or by repeating a keyword such as <b>--mgsnode=</b> or <b>--servicenode=</b>.</p> <h2>EXAMPLES</h2>
<p>Combined MGS and MDT for filesystem 'testfs' on node e.g. cfs21:</p> <pre><b># mkfs.lustre --fsname=testfs --index=0 --mdt --mgs /dev/sda1</b>
</pre> <p>OST for filesystem 'testfs' on any node using the above MGS:</p> <pre><b># mkfs.lustre --fsname=testfs --index=0 --ost --mgsnode=cfs21@tcp0 /dev/sdb</b>
</pre> <p>Combined MGS and MDT for filesystem 'testfs' on failover pair cfs21 and cfs22:</p> <pre><b># mkfs.lustre --fsname=testfs --index=0 --mdt --mgs --servicenode=cfs21@tcp0,cfs21ib@o2ib0 --servicenode=cfs22@tcp0,cfs22ib@o2ib0 /dev/sda1</b>
</pre> <p>OST for filesystem 'testfs' using the above MGS and having a failover partner cfs24:</p> <pre><b># mkfs.lustre --fsname=testfs --index=1 --ost --mgsnode=cfs21@tcp0,cfs21ib@o2ib0:cfs22@tcp0,cfs22ib@o2ib0 --failnode=cfs24@tcp0,cfs24ib@o2ib0 /dev/sdb</b>
</pre> <p>Standalone MGS on e.g. node cfs22:</p> <pre><b># mkfs.lustre --mgs /dev/sda1</b>
</pre> <p>MDT for filesystem 'myfs1' on any node, using the above MGS:</p> <pre><b># mkfs.lustre --fsname=myfs1 --index=0 --mdt --mgsnode=cfs22@tcp0 /dev/sda2</b>
</pre> <p>Create zfs pool 'zfspool' on two root vdevs each a mirror of two disks and create mdt/mgs on filesystem 'zfspool/mdt1':</p> <pre><b># mkfs.lustre --fsname=testfs --index=0 --mdt --mgs zfspool/mdt1 mirror /dev/sdb /dev/sdc mirror /dev/sdd /dev/sde</b>
</pre> <p>Output build version of the mkfs.lustre utiltiy e.g. 2.15.52_175_ge7aa83d:</p> <pre><b># mkfs.lustre --version</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>mkfs.lustre</b> is part of the <b>lustre</b>(7) filesystem package since release 1.4.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lfs/">lfs</a></b>(1), <b>lustre</b>(7), <b>lctl</b>(8), <b><a href="/docs/linux/man/8-mke2fs/">mke2fs</a></b>(8), <b>mount.lustre</b>(8), <b>tunefs.lustre</b>(8), <b><a href="/docs/linux/man/8-zpool/">zpool</a></b>(8)</p>
