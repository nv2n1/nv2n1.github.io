---
title: "mount.lustre_tgt(8)"
name: "mount-lustre_tgt"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mount-lustre_tgt/"
description: "mount.lustre, mount.lustre_tgt – mount helper for Lustre client/target service"
---

<p>mount.lustre, mount.lustre_tgt – mount helper for Lustre client/target service</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mount -t lustre</code></td> <td><b>[</b>-o <i>OPTIONS</i>] <i>MGSNAME</i>:/<i>FSNAME</i> <i>CLIENT_MOUNTPOINT</i></td> </tr>
</table><table> <tr> <td><code>mount -t lustre_tgt</code></td> <td><b>[</b>-o <i>OPTIONS</i>] <i>BLOCK_DEVICE</i> <i>SERVER_MOUNTPOINT</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>mount.lustre</b> and <b>mount.lustre_tgt</b> are used to start a Lustre client or target service, respectively. They should not be called directly; rather they are helper programs invoked through <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) as above when the <b>lustre</b> or <b>lustre_tgt</b> filesystem type is used. Lustre clients and targets are stopped by using the <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8) command.</p>
<p>There are two forms for the device option passed to the <i>mount</i> command, depending on whether a client or a target service is started:</p>
<dl> 
<dt><i>MGSNAME</i><b>:/</b><i>FSNAME[</i><b>/</b><i>SUBDIR</i><b>]</b></dt> 
<dd>mounts the Lustre client filesystem named <i>FSNAME</i> (optionally starting at subdirectory <i>SUBDIR</i> within the filesystem, if specified) by contacting the Management Service at <i>MGSNAME</i>.</dd> 
<dt><i>CLIENT_MOUNTPOINT</i></dt> 
<dd>is the directory where the client filesystem will be mounted and accessed. A client filesystem will typically be listed in <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5) for automatic mount at boot time, is usable like any local filesystem, and provides a full POSIX-compilant interface.</dd> 
<dt><i>MGSNAME</i><b>:=</b><i>MGSNODE[</i><b>:</b><i>MGSNODE</i><b>]</b></dt> 
<dd>The <i>MGSNAME</i> may be a colon-separated list of <i>MGSNODE</i> servers where the MGS service may run. Multiple <i>MGSNODE</i> values can be specified if the MGS service is configured for High Availability and may be running on any one of the nodes.</dd> 
<dt><i>MGSNODE</i><b>:=</b><i>MGSNID[</i><b>,</b><i>MGSNID</i><b>]</b></dt> 
<dd>Each <i>MGSNODE</i> may specify a comma-separated list of NIDs, if there are different LNet interfaces for the same <i>MGSNODE</i>.</dd> 
<dt><i>MGSNID</i><b>:=</b><i>HOST</i><b>@</b><i>NETTYPE</i><b></b>[<i>NET_NUMBER</i>]</dt> 
<dd>Each <i>MGSNID</i> contains a hostname that can be resolved via the <b><a href="/docs/linux/man/5-hosts/">hosts</a></b>(5) name service in <b><a href="/docs/linux/man/5-nsswitch-conf/">nsswitch.conf</a></b>(5), or a numeric IP, IB, or other address that does not need resolution. The <b>@</b><i>NETTYPE</i> is the LNet network type, such as <b>@tcp</b>, <b>@o2ib</b> or other supported LND type, <b>@tcp0</b> if unspecified. The optional <i>NET_NUMBER</i> is the network number for that <i>NETTYPE</i>, or 0 if unspecified.</dd> 
<dt><i>BLOCK_DEVICE</i></dt> 
<dd>specifies the physical disk or ZFS dataset uses to start the target service formatted by the <b>mkfs.lustre</b>(8) command. The <i>BLOCK_DEVICE</i> may be specified using <b>-L</b><i>LABEL</i> to find the first block device with that label (e.g. <b>testfs-MDT0000</b>), or by UUID using the <b>-U</b><i>UUID</i> option. Care should be taken if there is a device-level backup of the target filesystem, which would have a duplicate label and UUID if it is not changed with <b><a href="/docs/linux/man/8-tune2fs/">tune2fs</a></b>(8) or similar.</dd> 
<dt><i>SERVER_MOUNTPOINT</i></dt> 
<dd>is the directory where the target filesystem will be mounted, but is only useful for <b><a href="/docs/linux/man/1-df/">df</a></b>(1) to show the current space usage, and <b><a href="/docs/linux/man/3-ioctl/">ioctl</a></b>(3) for block device operations such as <b><a href="/docs/linux/man/8-resize2fs/">resize2fs</a></b>(8) or <b><a href="/docs/linux/man/8-fstrim/">fstrim</a></b>(8). It appears in <b>/proc/mounts</b> to show that <i>BLOCK_DEVICE</i> is in use.</dd>
</dl>
<p>After successful mount, Lustre clients may have additional parameters set according to those listed in <b>/etc/lustre/mount.client.params</b>, and/or the <b>/etc/lustre/mount.</b><i>FSNAME</i><b>.params</b> files, with lines in the same style as command-line arguments to <b>lctl-set_param</b>(8), with the form <i>PARAM</i>=<i>VALUE</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>mgssec=</b><i>FLAVOR</i></dt> 
<dd>Specifies the encryption flavour for the initial network RPC connection to the MGS node.</dd>
<dd>Non-security flavors are: <b>null</b>, <b>plain</b>, and <b>gssnull</b>, which respectively disable, or have no encryption or integrity features for testing purposes.</dd> 
 
<dd>Kerberos flavors are: <b>krb5n</b>, <b>krb5a</b>, <b>krb5i</b>, and <b>krb5p</b>.</dd> 
 
<dd>Shared-secret key flavors are: <b>skn</b>, <b>ska</b>, <b>ski</b>, and <b>skpi</b>.</dd> 
 
<dd>See <b>lgss_sk</b>(8) for more details. The security flavour for client-to-server connections is specified in the filesystem configuration that the client fetches from the MGS.</dd></dl>
<dl> 
<dt><b>skpath=</b><i>FILE</i><b>|</b><i>DIRECTORY</i></dt> 
<dd>Path to a file or directory with the keyfile(s) to load for this mount command. Keys are inserted into the KEY_SPEC_SESSION_KEYRING keyring with a description containing &quot;lustre:&quot; and a suffix which depends on whether the context of the mount command is for an MGS, MDT/OST, or client. If no <b>skpath</b> is specified for client mounts, the mount command will automatically check for a keyfile named <b>.lgss</b> in the mount point directory and load it if present. This option is only available when built with --enable-gss.</dd> 
<dt><b>exclude=</b><i>OSTLIST</i></dt> 
<dd>Start a client or MDT with a (colon-separated) list of known inactive OSTs.</dd>
</dl> <h3>CLIENT OPTIONS</h3>
<p>In addition to the standard options listed in <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), Lustre understands the following <b>client-specific</b> options:</p>
<dl> 
<dt><b>flock</b></dt> 
<dd>Enable full distributed <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) support, coherent across all client nodes also using this mount option. This is useful if applications need coherent userspace file locking across multiple client nodes, has no measurable performance impact in modern (2.x) versions of Lustre, is therefore the recommended mode, and is enabled by default in Lustre 2.12.3 and newer.</dd> 
<dt><b>localflock</b></dt> 
<dd>Enable local <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) support, using only client-local file locking. This is faster than mounting with the <b>flock</b> option, and can be used for applications that depend on functioning <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) but run only on a single node.</dd> 
<dt><b>noflock</b></dt> 
<dd>Disables <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) support entirely. Applications calling <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) will get an <b>ENOSYS</b> error. It is possible to mount clients with different options, and only those mounted with <b>flock</b> will be coherent amongst each other.</dd> 
<dt><b>lazystatfs</b></dt> 
<dd>Allows <b><a href="/docs/linux/man/2-statfs/">statfs</a></b>(2) (as used by <b><a href="/docs/linux/man/1-df/">df</a></b>(1) and <b><a href="/docs/linux/man/1-lfs-df/">lfs-df</a></b>(1)) to return even if some OST or MDT is unresponsive or has been temporarily or permanently disabled in the configuration. This avoids blocking until all of the targets are available. This is the default since Lustre 2.9.0.</dd> 
<dt><b>nolazystatfs</b></dt> 
<dd>Requires that <b><a href="/docs/linux/man/2-statfs/">statfs</a></b>(2) block until all OSTs and MDTs are available and have returned space usage.</dd> 
<dt><b>user_xattr</b></dt> 
<dd>Enable get/set of extended attributes by regular users. See the <b><a href="/docs/linux/man/5-attr/">attr</a></b>(5) manual page.</dd> 
<dt><b>nouser_xattr</b></dt> 
<dd>Disable use of extended attributes by regular users. Root and system processes can still use extended attributes.</dd> 
<dt><b>always_ping</b></dt> 
<dd>Force a client to keep pinging even if servers have enabled suppress_pings.</dd> 
<dt><b>verbose</b></dt> 
<dd>Enable mount/remount/umount console messages.</dd> 
<dt><b>noverbose</b></dt> 
<dd>Disable mount/remount/umount console messages.</dd> 
<dt><b>user_fid2path</b></dt> 
<dd>Enable FID to path translation by regular users via <b>lfs fid2path</b>.</dd> 
<dt><b>nouser_fid2path</b></dt> 
<dd>Disable FID to path translation by regular users. Root and process with CAP_DAC_READ_SEARCH can still perform FID to path translation.</dd> 
<dt><b>network=</b><i>NET</i></dt> 
<dd>Limit connections from the client to be on the network NID specified by 'net'. ´net´ designates a single network NID, like 'o2ib2' or 'tcp1'. This option can be useful in case of several Lustre client mount points on the same node, with each mount point using a different network. It is also interesting when running Lustre clients from containers, by restricting each container to a specific network.</dd>
<dd>Warning! 'network' option is incompatible with LNet Dynamic Peer Discovery. If you want to restrict client NID, please make sure LNet Dynamic Peer Discovery is disabled.</dd></dl>
<dl> 
<dt><b>mgsname=</b><i>MGSNAME</i></dt> 
<dd>Specify a custom hostname for the MGS that will be displayed in <b>/proc/mounts</b> instead of the resolved IP address. The network type (e.g., <b>@tcp</b>, <b>@o2ib</b>) is automatically extracted from the first MGS NID in the device string and should be included in the hostname. If this option is not specified and the device string contains a hostname (not an IP address), the hostname will be automatically extracted and used to generate the mgsname option. This option is purely cosmetic and does not affect the actual connection to the MGS, which is still determined by the device string. This can be useful for making mount entries more readable in system monitoring tools and if MGSNAME is specified as a hostname with DNS resolution that resolves to multiple NIDs instead of numeric addresses.</dd> 
<dt><b>test_dummy_encryption</b></dt> 
<dd>Enable test dummy encryption mode.</dd>
</dl><dl> 
<dt><b>noencrypt</b></dt> 
<dd>Disable Lustre client-side encryption. By default, Lustre client-side encryption is enabled, letting users define encryption policies on a per-directory basis. fscrypt userspace tool can be used for that purpose, see https://github.com/google/fscrypt</dd> 
<dt><b>retry=</b><i>NUM</i></dt> 
<dd>Specify the number of times the mount attempt may be retried by the client, with an interval starting at 32 seconds for the first 5 minutes, and doubling for every two retries after that.</dd>
</dl> <h3>SERVER OPTIONS</h3>
<p>In addition to the standard mount options and backing disk type (e.g. ldiskfs) options listed in <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), Lustre understands the following <b>server-specific</b> options:</p>
<dl> 
<dt><b>acl</b></dt> 
<dd>Enable POSIX Access Control List support for all clients. See the <b><a href="/docs/linux/man/5-acl/">acl</a></b>(5) manual page.</dd> 
<dt><b>no_create</b></dt> 
<dd>Do not allow objects to be created on an OST, or new directories on an MDT after mounting. This allows a (potentially newly-formatted) MDT or OST to be started without clients starting to use it immediately. To allow the new target to be used for allocation, unmount and mount the target again without this option, or run <b>'lctl set_param obdfilter.</b><i>FSNAME</i><b>-OST</b><i>XXXX</i><b>.no_create=0'</b> or <b>'lctl set_param mdt.</b><i>FSNAME</i><b>-MDT</b><i>XXXX</i><b>.no_create=0'</b> on the appropriate server node. <b>NOTE</b>: this does not start the OST or MDT read-only, it only disables the creation of new objects there. This means existing objects can be be read, modified, or deleted. If the OST or MDT is new then it will not have any objects on it yet.</dd> 
<dt><b>nosvc</b></dt> 
<dd>Only start the MGC (and MGS, if co-located) for a target service, and not the actual MDS or OSS service.</dd> 
<dt><b>noclient</b></dt> 
<dd>Do not allow any client connections other than the local interface to the local MGS. This is helpful for the lctl replace_nids and clear_conf commands to prevent unwanted client connections.</dd> 
<dt><b>nomgs</b></dt> 
<dd>Start an MDT with a co-located MGS without starting the MGS service.</dd> 
<dt><b>noscrub</b></dt> 
<dd>Do not trigger OI scrub automatically when an inconsistency is detected. It is still possible to start explicitly using the <b>lctl lfsck_start</b>.</dd> 
<dt><b>skip_lfsck</b></dt> 
<dd>Do not resume the former paused/crashed LFSCK automatically when mounting.</dd> 
<dt><b>abort_recov</b></dt> 
<dd>Abort client recovery and start the target service immediately.</dd> 
<dt><b>md_stripe_cache_size=</b><i>cache_size</i></dt> 
<dd>Sets the MD RAID 'stripe_cache_size' parameter to <i>cache_size</i> KiB for server OST or MDT block device with a striped RAID configuration.</dd> 
<dt><b>recovery_time_soft=</b><i>timeout</i></dt> 
<dd>Allow <i>timeout</i> seconds for clients to reconnect for recovery after a server crash. This timeout will be incrementally extended if it is about to expire and the server is still handling new connections from recoverable clients. The default soft recovery timeout is set to 300 seconds (5 minutes).</dd> 
<dt><b>recovery_time_hard=</b><i>timeout</i></dt> 
<dd>The server will be allowed to incrementally extend its timeout up to a hard maximum of 'timeout' seconds. The default hard recovery timeout is set to 900 seconds (15 minutes).</dd>
</dl> <h2>COMMAND-LINE OPTIONS</h2>
<p>Some command-line options for <b>mount.lustre</b> itself may passed from the <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) command-line, but are mostly only available for debugging if the <b>mount.lustre</b>(8) command is run directly. These are separate from the mountpoint options passed to <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2) for the mountpoint itself, which are listed in the <b>OPTIONS</b> section.</p>
<dl> 
<dt><b>-f</b>, <b>--fake</b></dt> 
<dd>Fake filesystem mount, setting client-specific parameters and adding it to <b>/etc/fstab</b> without actually calling the <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2) system call. Together with the <b>-v</b> option this will show what mount options would be set for the filesystem.</dd> 
<dt><b>--force</b></dt> 
<dd>Force mounting the filesystem even if it appears to already be mounted.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage message and exit.</dd> 
<dt><b>-n</b>, <b>--nomtab</b></dt> 
<dd>Do not update the <b>/etc/fstab</b> file after the mount has successfully completed.</dd> 
<dt><b>-o</b>, <b>--options</b></dt> 
<dd>Specify the list of <b>OPTIONS</b> to pass to the kernel for <i>MOUNTPOINT</i>. These are normally passed from the <b>mount</b> command, but can be specified directly for debugging purposes.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print extra information during mounting. This will be passed on from <b>mount</b>.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the build version of the <b>mount.lustre</b> binary and exit.</dd>
</dl> <h2>BUGS</h2>
<p>Not very many mount options can be changed with <b>-o remount</b>.</p> <h2>EXAMPLES</h2>
<p>Start a client for the Lustre filesystem <b>testfs</b> at the mount point <b>/mnt/myfilesystem</b>. The Management Service is running on a node reachable via NID <b>cfs21@tcp0</b>:</p> <pre>client#<b> mount -t lustre cfs21@tcp0:/testfs /mnt/myfilesystem</b>
</pre> <p>Like above example, but mount subdirectory <b>dir</b> as fileset:</p> <pre>client#<b> mount -t lustre cfs21@tcp0:/testfs/dir /mnt/myfilesystem</b>
</pre> <p>Like above example, but the Management Service is running on one of the service nodes <b>mgs1</b> and <b>mgs2</b>, are two different hosts separated by a colon and served as a failover pair, and have both TCP and IB addresses. Lustre tries the first one, and if that fails, it tries the second one. On each service node, the comma-separated NIDs refer to different interfaces on the same host, and the Lustre client chooses the best one for communication based on which network interfaces are available locally:</p> <pre>client#<b> mount -t lustre mgs1@tcp0,mgs1ib@o2ib0:mgs2@tcp0,mgs2ib@o2ib0:/testfs /mnt/fs</b>
</pre> <p>Start the Lustre metadata target service from <b>/dev/sda1</b> on mountpoint <b>/mnt/test/mdt</b>:</p> <pre>mds#<b> mount -t lustre_tgt /dev/sda1 /mnt/test/mdt</b>
</pre> <p>Start the <b>testfs-MDT0000</b> service (by using the disk label), but aborts the Lustre client recovery process for the case that clients are known to be unavailable:</p> <pre>mds#<b> mount -t lustre_tgt -L testfs-MDT0000 -o abort_recov /mnt/test/mdt</b>
</pre> <p>Mount a client filesystem with a custom MGS name for display purposes. The network type <b>@o2ib</b> will be automatically appended to the MGS hostname <b>cfs-mgs</b> in <b>/proc/mounts</b>:</p> <pre>client#<b> mount -t lustre -o mgsname=cfs-mgs@o2ib 10.0.0.2@o2ib,10.0.0.4@o2ib:/testfs /myfs</b>
</pre> <p>Mount a client filesystem with automatic MGS name generation. The hostname <b>test-mgs</b> will be automatically extracted from the device string and <b>mgsname=test-mgs@tcp</b> will be appended to the list of mount options for display in <b>/proc/mounts</b>:</p> <pre>client#<b> mount -t lustre test-mgs@o2ib:/testfs /mnt/myfs</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>mount.lustre</b> and <b>mount.lustre_tgt</b> are part of the <b>lustre</b>(7) filesystem package. <b>mount.lustre</b> was added in release 0.10.0, and <b>mount.lustre_tgt</b> was added in release 2.13.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lfs/">lfs</a></b>(1), <b>lustre</b>(7), <b>lctl-set_param</b>(8), <b>mkfs.lustre</b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b>tunefs.lustre</b>(8)</p>
