---
title: "schroot-setup(5)"
name: "schroot-setup"
section: "5"
letter: "s"
url: "/docs/linux/man/5-schroot-setup/"
description: "schroot-setup – schroot chroot setup scripts"
---

<p>schroot-setup – schroot chroot setup scripts</p> <h2>DESCRIPTION</h2>
<p><b>schroot</b> uses scripts to set up and then clean up the chroot environment. The directory <b><i>/etc/schroot/setup.d</i></b> contains scripts run when a chroot is created and destroyed. Several environment variables are set while the scripts are being run, which allows their behaviour to be customised, depending upon, for example, the type of chroot in use.</p>
<p>The scripts are run in name order, like those run by <b><a href="/docs/linux/man/8-init/">init</a></b>(8), by using the same style of execution as <b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8).</p>
<p>The setup scripts are all invoked with two options:</p>
<dl> 
<dt>1</dt> 
<dd>The action to perform.</dd> 
 
<dd>When a session is first started, the chroot is set up by running the scripts in /etc/schroot/setup.d with the ‘setup-start’ option. When the session is ended, the scripts in <i>/etc/schroot/setup.d</i> are run in reverse order with the ‘setup-stop’ option.</dd> 
<dt>2</dt> 
<dd>The chroot status.</dd> 
 
<dd>This is either ‘ok’ if there are no problems, or ‘fail’ if something went wrong. For example, particular actions may be skipped on failure.</dd>
</dl>
<p>Note that the scripts should be <i>idempotent</i>. They <b>must</b> be idempotent during the ‘setup-stop’ phase, because they may be run more than once, for example on failure.</p> <h2>ENVIRONMENT</h2> <h3>General variables</h3>
<dl> 
<dt>AUTH_USER</dt> 
<dd>The username of the user the command in the chroot will run as.</dd> 
<dt>CHROOT_NAME</dt> 
<dd>The chroot name. Note that this is the name of the original chroot before session creation; you probably want SESSION_ID.</dd> 
<dt>LIBEXEC_DIR</dt> 
<dd>The directory under which helper programs are located.</dd> 
<dt>MOUNT_DIR</dt> 
<dd>The directory under which non-filesystem chroots are mounted (e.g. block devices and LVM snapshots).</dd> 
<dt>PID</dt> 
<dd>The process ID of the schroot process.</dd> 
<dt>PLATFORM</dt> 
<dd>The operating system platform schroot is running upon. This may be used to introduce platform-specific behaviour into the setup scripts where required. Note that the HOST variables are probably what are required. In the context of schroot, the platform is the supported configuration and behaviour for a given architecture, and may be identical between different architectures.</dd> 
<dt>SESSION_ID</dt> 
<dd>The session identifier.</dd> 
<dt>VERBOSE</dt> 
<dd>Set to ‘quiet’ if only error messages should be printed, ‘normal’ if other messages may be printed as well, and ‘verbose’ if all messages may be printed. Previously called AUTH_VERBOSITY.</dd> 
<dt>CHROOT_SESSION_CREATE</dt> 
<dd>Set to ‘true’ if a session will be created, otherwise ‘false’.</dd> 
<dt>CHROOT_SESSION_CLONE</dt> 
<dd>Set to ‘true’ if a session will be cloned, otherwise ‘false’.</dd> 
<dt>CHROOT_SESSION_PURGE</dt> 
<dd>Set to ‘true’ if a session will be purged, otherwise ‘false’.</dd> 
<dt>CHROOT_SESSION_SOURCE</dt> 
<dd>Set to ‘true’ if a session will be created from a source chroot, otherwise ‘false’.</dd> 
<dt>CHROOT_TYPE</dt> 
<dd>The type of the chroot. This is useful for restricting a setup task to particular types of chroot (e.g. only block devices or LVM snapshots).</dd> 
<dt>CHROOT_NAME</dt> 
<dd>The name of the chroot. This is useful for restricting a setup task to a particular chroot, or set of chroots.</dd> 
<dt>CHROOT_ALIAS</dt> 
<dd>The name of the alias used to select the chroot. This is useful for specialising a setup task based upon one of its alternative alias names, or the default chroot name. For example, it could be used to specify additional sources in <i>/etc/apt/sources.list</i>, such as a stable-security alias for a stable chroot, or an experimental alias for an unstable chroot.</dd> 
<dt>CHROOT_DESCRIPTION</dt> 
<dd>The description of the chroot.</dd> 
<dt>CHROOT_MOUNT_LOCATION</dt> 
<dd>The location to mount the chroot. It is used for mount point creation and mounting.</dd> 
<dt>CHROOT_LOCATION</dt> 
<dd>The location of the chroot inside the mount point. This is to allow multiple chroots on a single filesystem. Set for all mountable chroot types.</dd> 
<dt>CHROOT_PATH</dt> 
<dd>The absolute path to the chroot. This is typically CHROOT_MOUNT_LOCATION and CHROOT_LOCATION concatenated together. This is the path which should be used to access the chroots.</dd>
</dl> <h3>Plain and directory chroot variables</h3>
<p>These chroot types use only general variables.</p> <h3>File variables</h3>
<dl> 
<dt>CHROOT_FILE</dt> 
<dd>The file containing the chroot files.</dd> 
<dt>CHROOT_FILE_REPACK</dt> 
<dd>Set to ‘true’ to repack the chroot into an archive file on ending a session, otherwise ‘false’.</dd>
</dl> <h3>Mountable chroot variables</h3>
<p>These variables are only set for directly mountable chroot types.</p>
<dl> 
<dt>CHROOT_MOUNT_DEVICE</dt> 
<dd>The device to mount containing the chroot.</dd> 
<dt>CHROOT_MOUNT_OPTIONS</dt> 
<dd>Options to pass to <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8).</dd> 
<dt>CHROOT_LOCATION</dt> 
<dd>The location of the chroot inside the mount point. This allows the existence of multiple chroots on a single filesystem.</dd>
</dl> <h3>Filesystem union variables</h3>
<dl> 
<dt>CHROOT_UNION_TYPE</dt> 
<dd>Union filesystem type.</dd> 
<dt>CHROOT_UNION_MOUNT_OPTIONS</dt> 
<dd>Union filesystem mount options.</dd> 
<dt>CHROOT_UNION_OVERLAY_DIRECTORY</dt> 
<dd>Union filesystem overlay directory (writable).</dd> 
<dt>CHROOT_UNION_UNDERLAY_DIRECTORY</dt> 
<dd>Union filesystem underlay directory (read-only).</dd>
</dl> <h3>Block device variables</h3>
<dl> 
<dt>CHROOT_DEVICE</dt> 
<dd>The device containing the chroot root filesystem. This is usually, but not necessarily, the device which will be mounted. For example, for a LVM snapshot this will be the original logical volume.</dd>
</dl> <h3>LVM snapshot variables</h3>
<dl> 
<dt>CHROOT_LVM_SNAPSHOT_NAME</dt> 
<dd>Snapshot name to pass to <b><a href="/docs/linux/man/8-lvcreate/">lvcreate</a></b>(8).</dd> 
<dt>CHROOT_LVM_SNAPSHOT_DEVICE</dt> 
<dd>The name of the LVM snapshot device.</dd> 
<dt>CHROOT_LVM_SNAPSHOT_OPTIONS</dt> 
<dd>Options to pass to <b><a href="/docs/linux/man/8-lvcreate/">lvcreate</a></b>(8).</dd>
</dl> <h3>Custom variables</h3>
<p>Custom keys set in <i>schroot.conf</i> will be uppercased and set in the environment as described in <b>schroot.conf</b>(5).</p> <h2>FILES</h2> <h3>Setup script configuration</h3>
<p>The directory <b><i>/etc/schroot/default</i></b> contains the default settings used by setup scripts.</p>
<dl> 
<dt><b><i>config</i></b></dt> 
<dd>Main configuration file read by setup scripts. The format of this file is described in <b>schroot-script-config</b>(5). This is the default value for the <i>script-config</i> key. Note that this was formerly named <i>/etc/schroot/script-defaults</i>. The following files are referenced by default:</dd> 
<dt><b><i>copyfiles</i></b></dt> 
<dd>A list of files to copy into the chroot from the host system. Note that this was formerly named <i>/etc/schroot/copyfiles-defaults</i>.</dd> 
<dt><b><i>fstab</i></b></dt> 
<dd>A file in the format described in <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5), used to mount filesystems inside the chroot. The mount location is relative to the root of the chroot. Note that this was formerly named <i>/etc/schroot/mount-defaults</i>.</dd> 
<dt><b><i>nssdatabases</i></b></dt> 
<dd>System databases (as described in <i>/etc/nsswitch.conf</i> on GNU/Linux systems) to copy into the chroot from the host. Note that this was formerly named <i>/etc/schroot/nssdatabases-defaults</i>.</dd>
</dl> <h3>Setup scripts</h3>
<p>The directory <b><i>/etc/schroot/setup.d</i></b> contains the chroot setup scripts.</p>
<dl> 
<dt><b><i>00check</i></b></dt> 
<dd>Print debugging diagnostics and perform basic sanity checking.</dd> 
<dt><b><i>05file</i></b></dt> 
<dd>Unpack, clean up, and repack file-based chroots.</dd> 
<dt><b><i>05fsunion</i></b></dt> 
<dd>Create and remove union filesystems.</dd> 
<dt><b><i>05lvm</i></b></dt> 
<dd>Create and remove LVM snapshots.</dd> 
<dt><b><i>10mount</i></b></dt> 
<dd>Mount and unmount filesystems.</dd> 
<dt><b><i>15binfmt</i></b></dt> 
<dd>Sets up the QEMU user emulator using binfmt-support. This permits a chroot for a different CPU architecture to be used transparently, providing an alternative to cross-compiling or whole-machine emulation.</dd> 
<dt><b><i>15killprocs</i></b></dt> 
<dd>Kill processes still running inside the chroot when ending a session, which would prevent unmounting of filesystems and cleanup of any other resources.</dd> 
<dt><b><i>20copyfiles</i></b></dt> 
<dd>Copy files from the host system into the chroot. Configure networking by copying <i>hosts</i> and <i>resolv.conf</i>, for example.</dd> 
<dt><b><i>20nssdatabases</i></b></dt> 
<dd>Configure system databases by copying passwd, shadow, group etc. into the chroot.</dd> 
<dt><b><i>50chrootname</i></b></dt> 
<dd>Set the chroot name (<i>/etc/debian_chroot</i>) in the chroot. This may be used by the shell prompt to display the current chroot.</dd>
</dl> <h2>AUTHORS</h2>
<p>Roger Leigh.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2012 Roger Leigh &lt;rleigh@codelibre.net&gt;</p>
<p><b>schroot</b> is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><b>schroot</b>(1), <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5), <b>schroot.conf</b>(5), <b>schroot-script-config</b>(5), <b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8).</p>
