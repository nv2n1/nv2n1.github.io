---
title: "tunefs.lustre(8)"
name: "tunefs-lustre"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tunefs-lustre/"
description: "tunefs.lustre – modify the Lustre configuration information on a disk"
---

<p>tunefs.lustre – modify the Lustre configuration information on a disk</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tunefs.lustre</code></td> <td>[<i>OPTIONS</i>] <i>DEVICE</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>tunefs.lustre</b> is used to modify the configuration information on a Lustre target disk. This includes upgrading old (pre-Lustre 1.6) disks. This does not reformat the disk or erase the target information, but modifying the configuration information can result in an unusable filesystem. You have been warned.</p>
<p>Changes made here will affect a filesystem only when the target is next mounted.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--comment=</b><i>COMMENT</i></dt> 
<dd>Set user comment about this disk, ignored by Lustre.</dd> 
<dt><b>--dryrun</b></dt> 
<dd>Only print what would be done; does not affect the disk.</dd> 
<dt><b>--erase-param</b><i> PARAM</i></dt> 
<dd>Remove all previously stored instances of the parameter <i>param</i>. Attempts to remove a non-existing parameter appear as successful ones.</dd> 
<dt><b>--erase-params</b></dt> 
<dd>Remove all previously stored parameter info.</dd> 
<dt><b>--failnode=</b><i>NID,...</i></dt> 
<dd>Set the NID(s) of a failover partner. This option can be repeated as desired. Cannot be used with <b>--servicenode</b>.</dd> 
<dt><b>--servicenode=</b><i>NID,....</i></dt> 
<dd>Set the NID(s) of all service partner. This option treats all nodes as equal service nodes. Cannot be used with <b>--failnode</b>.</dd> 
<dt><b>--fsname=</b><i>FILESYSTEM_NAME</i></dt> 
<dd>The Lustre filesystem this service will be part of. Default is 'lustre'.</dd> 
<dt><b>--index=</b><i>INDEX</i></dt> 
<dd>Force a particular OST or MDT index.</dd> 
<dt><b>--mountfsoptions=</b><i>OPTS</i></dt> 
<dd>Set the persistent mount options that will be used when Lustre fs. WARNING: unlike earlier versions of <b>tunefs.lustre</b>, this version completely replaces the existing mount options with those specified on the command line, issuing a warning on stderr if any of the default mount options are omitted. The defaults for ldiskfs are</dd> 
<dt><b>OST :</b></dt> 
<dd><i>errors=remount-ro,mballoc,extents</i></dd> 
<dt><b>MGS/MDT</b>:</dt> 
<dd><i>errors=remount-ro,user_xattr</i></dd>
</dl>
<p><b>DO NOT</b> alter the default mount options unless you know what you are doing.</p>
<dl> 
<dt><b>--backfs-mount-opts=</b><i>OPTS</i></dt> 
<dd>Use these options for mounting backing fs while tunefs.lustre is working.</dd> 
<dt><b>--network=</b><i>NET,...</i></dt> 
<dd>Network(s) to restrict this ost/mdt to. This option can be repeated as desired.</dd> 
<dt><b>--mgs</b></dt> 
<dd>Add a configuration management service to this target.</dd> 
<dt><b>--mgsnode=</b><i>NID,...</i></dt> 
<dd>Set the NID(s) of the MGS node, required for all targets other than the MGS.</dd> 
<dt><b>--nomgs</b></dt> 
<dd>Remove a configuration management service to this target.</dd> 
<dt><b>--skipmmp</b></dt> 
<dd>Disable Multi-Mount Protection (MMP) feature even when failover nodes are configured. By default, MMP is automatically enabled when failover is configured. Use this option only if you have alternative mount protection mechanisms in place. This will remove the MMP feature from the filesystem if it was previously enabled. <b>WARNING:</b> Disabling MMP without alternative protection may lead to filesystem corruption.</dd> 
<dt><b>--param</b><i> KEY</i><b>=</b><i>VALUE</i></dt> 
<dd>Set permanent parameter <i>KEY</i> to value <i>VALUE</i>. This option can be repeated as desired. All previously stored instances of <i>KEY</i> are removed, and new instances specified in the command line are added. Typical options might include:</dd>
</dl>
<p><i>--param sys.timeout=40</i></p><p>System obd timeout</p><p><i>--param lov.stripesize=2M</i></p><p>Default stripe size</p><p><i>--param lov.stripecount=2</i></p><p>Default stripe count</p><p><i>--param failover.mode=failout</i></p><p>Return errors instead of waiting for recovery</p> <dl> 
<dt><b>--force-nohostid</b></dt> 
<dd>Ignore unset hostid for ZFS import protection. To set hostid either set spl_hostid option for spl.ko or set /etc/hostid, see <a href="/docs/linux/man/8-zgenhostid/">zgenhostid</a>(8).</dd> 
<dt><b>--mountdata-reset-from=<i>DEV</i>|<i>FILE</i></b></dt> 
<dd>Reset the CONFIGS/mountdata file using the path to a similar local device or a backup CONFIG/mountdata file.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Print less information.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print more information.</dd> 
<dt><b>--writeconf</b></dt> 
<dd>Erase the configuration logs for the filesystem that this server is part of, and regenerate them. This is very dangerous. All clients must be unmounted and servers for this filesystem should be stopped. All targets (OSTs/MDTs) must then be restarted to regenerate the logs. No clients should be started until all targets have restarted.</dd>
</dl>
<p>Correct order of operations is:</p>
<pre>* Unmount all clients of this filesystem.
* Unmount MDT and all OSTs of this filesystem.
<b>* Run </b>tunefs.lustre --writeconf &lt;device&gt;<b> on every server.</b>
* Mount MDT and OSTs.
* Mount clients
</pre>
<dl> 
<dt><b>--nolocallogs</b></dt> 
<dd>Use configuration logs from the MGS, not local ones.</dd>
</dl>
<p>There is feature that starts a target with a local copy of the config log in order to avoid a delay in communicating with the MGS and to load MGS log updates later on. However, that feature is not always useful.</p>
<p><b>replace_nids</b> changes config logs on the server side and local copies become invalid. <b>--nolocallogs</b> sets the <b>nolocallogs</b> mount flag, which causes the local copy of the config log to be ignored. The flag is reset once new logs are downloaded from MGS.</p>
<dl> 
<dt><b>--quota</b></dt> 
<dd>Enable space accounting on old 2.x devices.</dd> 
<dt><b>--replace</b></dt> 
<dd>Reset the state of a target that is already registered with the MGS and is returning an error (<b>EADDRINUSE</b>=<b>98</b>) that its index is already used, like:</dd>
</dl> <pre><b># mount -t lustre /dev/vg_testfs_ost1/lvost1</b>
<b>mount.lustre: mount failed: Address already in use</b>
</pre><p>This might happen if a new target is re-using the index of a previous target that was permanently removed or reformatted for some reason (e.g. hardware replacement, multiple disk failure), and <b>mkfs.lustre</b> was used to reformat the target without the <b>--repace</b> option. This can also happen if there was an error during initial target registration with the MGS (e.g. a network error or MGS failure on first mount). This stops the target trying to register with the MGS as a newly-added target with the filesystem.
<br/>
<b>NOTE:</b> this is a potentially dangerous operation that overrides internal safety checks in the filesystem. If it used incorrectly it may lead to filesystem corruption or data loss, so it should be used with caution after verifying that there are not two different devices using the same index number (e.g. by checking on all servers with <b><a href="/docs/linux/man/8-blkid/">blkid</a></b>(8) to that the filesystem UUIDs and volume names are unique).</p><h2>EXAMPLES</h2>
<p>Change the MGS NID address. (This should be done on every target disk, since they should all be contacting the same MGS.):</p> <pre><b># tunefs.lustre --erase-params --mgsnode=NEW_NID --writeconf /dev/sda</b>
</pre> <p>Remove all previous failover NID locations for this target, and add a new failover NID location for this target:</p> <pre><b># tunefs.lustre --param failover.node=192.168.0.13@tcp0 /dev/sda</b>
</pre> <p>Remove all failover NID locations for this target:</p> <pre><b># tunefs.lustre --erase-param failover.node /dev/sda</b>
</pre> <p>Force the targets to re-register with the MGS on their next mount to recreate the filesystem configuration logs in case of an error. This should be run for every target disk in the filesystem:</p> <pre><b># tunefs.lustre --writeconf /dev/vgtestfs/lvtestfs-mdt0</b>
<b># tunefs.lustre --writeconf /dev/vgtestfs/lvtestfs-ost0</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>tunefs.lustre</b> is part of the <b>lustre</b>(7) filesystem package since release 1.4.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lfs/">lfs</a></b>(1), <b>lustre</b>(7), <b><a href="/docs/linux/man/8-blkid/">blkid</a></b>(8), <b>lctl</b>(8), <b>mkfs.lustre</b>(8), <b>mount.lustre</b>(8)</p>
