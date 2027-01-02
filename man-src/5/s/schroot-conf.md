---
title: "schroot.conf(5)"
name: "schroot-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-schroot-conf/"
description: "schroot.conf – chroot definition file for schroot"
---

<p>schroot.conf – chroot definition file for schroot</p> <h2>DESCRIPTION</h2>
<p><b><i>schroot.conf</i></b> is a plain UTF-8 text file, describing the chroots available for use with schroot.</p>
<p>Comments are introduced following a ‘#’ (“hash”) character at the beginning of a line, or following any other text. All text right of the ‘#’ is treated as a comment.</p>
<p>The configuration format is an INI-style format, split into groups of key-value pairs separated by section names in square brackets.</p> <h3>General options</h3>
<p>A chroot is defined as a group of key-value pairs, which is started by a name in square brackets on a line by itself. The file may contain multiple groups which therefore define multiple chroots.</p>
<p>A chroot definition is started by the name of the chroot in square brackets. For example,</p>
<dl> 
 
<dd>[sid]</dd>
</dl>
<p>The name is subject to certain naming restrictions. For further details, see the section “<i>Chroot Names</i>” below.</p>
<p>This is then followed by several key-value pairs, one per line:</p>
<dl> 
<dt>type=<i></i><i>type</i><i></i></dt> 
<dd>The type of the chroot. Valid types are ‘plain’, ‘directory’, ‘file’, ‘loopback’, ‘block-device’, ‘btrfs-snapshot’, ‘zfs-snapshot’ and ‘lvm-snapshot’. If empty or omitted, the default type is ‘plain’. Note that ‘plain’ chroots do not run setup scripts and mount filesystems; ‘directory’ is recommended for normal use (see “<i>Plain and directory chroots</i>”, below).</dd> 
<dt>description=<i></i><i>description</i><i></i></dt> 
<dd>A short description of the chroot. This may be localised for different languages; see the section “<i>Localisation</i>” below.</dd> 
<dt>priority=<i></i><i>number</i><i></i></dt> 
<dd>Set the priority of a chroot. <i>number</i> is a positive integer indicating whether a distribution is older than another. For example, “oldstable” and “oldstable-security” might be ‘0’, while “stable” and “stable-security” are ‘1’, “testing” is ‘2’ and “unstable” is ‘3’. The values are not important, but the difference between them is. This option is deprecated and no longer used by schroot, but is still permitted to be used; it will be obsoleted and removed in a future release.</dd> 
<dt>message-verbosity=<i></i><i>verbosity</i><i></i></dt> 
<dd>Set the verbosity of messages printed by schroot when setting up, running commands and cleaning up the chroot. Valid settings are ‘quiet’ (suppress most messages), ‘normal’ (the default) and ‘verbose’ (show all messages). This setting is overridden by the options <i>--quiet</i> and <i>--verbose</i>.</dd> 
<dt>users=<i></i><i>user1,user2,...</i><i></i></dt> 
<dd>A comma-separated list of users which are allowed access to the chroot. If empty or omitted, no users will be allowed access (unless a group they belong to is also specified in <i>groups</i>).</dd> 
<dt>groups=<i></i><i>group1,group2,...</i><i></i></dt> 
<dd>A comma-separated list of groups which are allowed access to the chroot. If empty or omitted, no groups of users will be allowed access.</dd> 
<dt>root-users=<i></i><i>user1,user2,...</i><i></i></dt> 
<dd>A comma-separated list of users which are allowed <b>password-less</b> root access to the chroot. If empty or omitted, no users will be allowed root access without a password (but if a user or a group they belong to is in <i>users</i> or <i>groups</i>, respectively, they may gain access with a password). See the section “<i>Security</i>” below.</dd> 
<dt>root-groups=<i></i><i>group1,group2,...</i><i></i></dt> 
<dd>A comma-separated list of groups which are allowed <b>password-less</b> root access to the chroot. If empty or omitted, no users will be allowed root access without a password (but if a user or a group they belong to is in <i>users</i> or <i>groups</i>, respectively, they may gain access with a password). See the section “<i>Security</i>” below.</dd> 
<dt>aliases=<i></i><i>alias1,alias2,...</i><i></i></dt> 
<dd>A comma-separated list of aliases (alternate names) for this chroot. For example, a chroot named “sid” might have an ‘unstable’ alias for convenience. Aliases are subject to the same naming restrictions as the chroot name itself.</dd> 
<dt>profile=<i></i><i>directory</i><i></i></dt> 
 
<dt>script-config=<i></i><i>filename</i><i></i></dt> 
<dd>The behaviour of the chroot setup scripts may be customised on a per-chroot basis by setting a specific configuration profile. The directory is relative to <i>/etc/schroot</i>. The default is ‘default’. The files in this directory are sourced by the setup scripts, and so their behaviour may be customised by selecting the appropriate profile. Alternatives are ‘minimal’ (minimal configuration), ‘desktop’ (for running desktop applications in the chroot, making more functionality from the host system available in the chroot) and ‘sbuild’ (for using the chroot for Debian package building). Other packages may provide additional profiles. The default values of the keys <i>setup.config</i>, <i>setup.copyfiles</i>, <i>setup.fstab</i> and <i>setup.nssdatabases</i> are set based upon the <i>profile</i> setting.</dd>
<dd>Note that the <i>profile</i> key replaces the older <i>script-config</i> key. The <i>script-config</i> key is exactly the same as <i>profile</i>, but has “<i>/config</i>” appended to it. The default filename is ‘default/config’. Either of these keys may be used. If both are present, then <i>script-config</i> will take precedence (<i>profile</i> will be unset). <i>script-config</i> is deprecated and will be removed in a future release. Note that <i>profile</i> is equivalent to <i>script-config</i> if the file sourced by <i>script-config</i> only contains the standard variables provided by schroot; if any additional variables or shell script fragments have been added, please also set <i>setup.config</i>, which will continue to allow this file to be sourced. It is recommended to replace the use of the sourced file with additional keys in schroot.conf where possible, but it will continue to be possible to source an additional configuration file using <i>setup.config</i>.</dd> 
 
<dd>Desktop users should note that the fstab file <i>desktop/fstab</i> will need editing if you use gdm3; please see the comments in this file for further instructions. The <i>preserve-environment</i> key should also be set to ‘true’ so that the environment is preserved inside the chroot.</dd> 
 
<dd>If none of the configuration profiles provided above meet your needs, then they may be edited to further customise them, and/or copied and used as a template for entirely new profiles.</dd> 
 
<dd>Note that the different profiles have different security implications; see the section “<i>Security</i>” below for further details.</dd></dl>
<dl> 
<dt>setup.config=<i></i><i>filename</i><i></i></dt> 
<dd>This key specifies a file which the setup scripts will source when they are run. This defaults to the same value as set by <i>script-config</i>. The file is a Bourne shell script, and in consequence may contain any valid shell code, in addition to simple variable assignments. This will, for example, allow behaviour to be customised according to the specific chroot type or name. Note that the script will be sourced once for each and every script invocation, and must be idempotent.</dd>
<dd>All the default settings in this file are now settable using configuration keys in <i>schroot.conf</i>, as detailed below. Existing configurations should be modified to use these keys in place of this file. See <b>schroot-script-config</b>(5) for further details. This type of setup script configuration file is no longer provided as part of the standard profiles, but will continue to be sourced if present and this key is set.</dd></dl>
<dl> 
<dt>setup.copyfiles=<i></i><i>filename</i><i></i></dt> 
<dd>A file containing a list of files to copy into the chroot (one file per line). The file will have the same absolute location inside the chroot.</dd> 
<dt>setup.fstab=<i></i><i>filename</i><i></i></dt> 
<dd>The filesystem table file to be used to mount filesystems within the chroot. The format of this file is the same as for <i>/etc/fstab</i>, documented in <b><a href="/docs/linux/man/5-fstab/">fstab</a></b>(5). The only difference is that the mountpoint path <i>fs_dir</i> is relative to the chroot, rather than the root. Also note that mountpoints are canonicalised on the host, which will ensure that absolute symlinks point inside the chroot, but complex paths containing multiple symlinks may be resolved incorrectly; it is inadvisable to use nested symlinks as mountpoints.</dd> 
<dt>setup.nssdatabases=<i></i><i>filename</i><i></i></dt> 
<dd>A file listing the system databases to copy into the chroot. The default databases are ‘passwd’, ‘shadow’, ‘group’ and ‘gshadow’. Other potential databases which could be added include ‘services’, ‘protocols’, ‘networks’, and ‘hosts’. The databases are copied using <b><a href="/docs/linux/man/1-getent/">getent</a></b>(1) so all database sources listed in <i>/etc/nsswitch.conf</i> will be used for each database.</dd> 
<dt>setup.services=<i></i><i>service1,service2,...</i><i></i></dt> 
<dd>A comma-separated list of services to run in the chroot. These will be started when the session is started, and stopped when the session is ended.</dd> 
<dt>command-prefix=<i></i><i>command,option1,option2,...</i><i></i></dt> 
<dd>A comma-separated list of a command and the options for the command. This command and its options will be prefixed to all commands run inside the chroot. This is useful for adding commands such as nice, ionice or eatmydata for all commands run inside the chroot. nice and ionice will affect CPU and I/O scheduling. eatmydata ignores filesystem fsync operations, and is useful for throwaway snapshot chroots where you don't care about dataloss, but do care about high speed.</dd> 
<dt>personality=<i></i><i>persona</i><i></i></dt> 
<dd>Set the personality (process execution domain) to use. This option is useful when using a 32-bit chroot on 64-bit system, for example. Valid options on Linux are ‘bsd’, ‘hpux’, ‘irix32’, ‘irix64’, ‘irixn32’, ‘iscr4’, ‘linux’, ‘linux32’, ‘linux_32bit’, ‘osf4’, ‘osr5’, ‘riscos’, ‘scorvr3’, ‘solaris’, ‘sunos’, ‘svr4’, ‘uw7’, ‘wysev386’, and ‘xenix’. The default value is ‘linux’. There is also the special option ‘undefined’ (personality not set). For a 32-bit chroot on a 64-bit system, ‘linux32’ is the option required. The only valid option for non-Linux systems is ‘undefined’. The default value for non-Linux systems is ‘undefined’.</dd> 
<dt>preserve-environment=<i></i><i>true</i><i>|</i><i>false</i><i></i></dt> 
<dd>By default, the environment will not be preserved inside the chroot, instead a minimal environment will be used. Set to <i>true</i> to always preserve the environment. This is useful for example when running X applications inside the chroot, which need the environment to function correctly. The environment may also be preserved using the <i>--preserve-environment</i> option.</dd> 
<dt>shell=<i></i><i>shell</i><i></i></dt> 
<dd>When running a login shell a number of potential shells will be considered, in this order: the command in the SHELL environment variable (if <i>--preserve-environment</i> is used, or <i>preserve-environment</i> is enabled), the user's shell in the ‘passwd’ database, <i>/bin/bash</i> and finally <i>/bin/sh</i>. This setting overrides this list, and will use the shell specified. It may be overridden using the <i>--shell</i> option.</dd> 
<dt>environment-filter=<i></i><i>regex</i><i></i></dt> 
<dd>The environment to be set in the chroot will be filtered in order to remove environment variables which may pose a security risk. Any environment variable matching the specified POSIX extended regular expression will be removed prior to executing any command in the chroot.</dd>
<dd>Potentially dangerous environment variables are removed for safety by default using the following regular expression: “^(BASH_ENV|CDPATH|ENV|HOSTALIASES|IFS|KRB5_CONFIG|KRBCONFDIR|KRBTKFILE|KRB_CONF|LD_.*|LOCALDOMAIN|NLSPATH|PATH_LOCALE|RES_OPTIONS|TERMINFO|TERMINFO_DIRS|TERMPATH)$”.</dd></dl> <h3>Plain and directory chroots</h3>
<p>Chroots of type ‘plain’ or ‘directory’ are directories accessible in the filesystem. The two types are equivalent except for the fact that directory chroots run setup scripts, whereas plain chroots do not. In consequence, filesystems such as <i>/proc</i> are not mounted in plain chroots; it is the responsibility of the system administrator to configure such chroots by hand, whereas directory chroots are automatically configured. Additionally, directory chroots implement the <b>filesystem union chroot</b> options (see “<i>Filesystem Union chroot options</i>”, below).</p>
<p>These chroot types have an additional (mandatory) configuration option:</p>
<dl> 
<dt>directory=<i></i><i>directory</i><i></i></dt> 
<dd>The directory containing the chroot environment. This is where the root will be changed to when executing a login shell or a command. The directory must exist and have read and execute permissions to allow users access to it. Note that on Linux systems it will be bind-mounted elsewhere for use as a chroot; the directory for ‘plain’ chroots is mounted with the <i>--rbind</i> option to <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), while for ‘directory’ chroots <i>--bind</i> is used instead so that sub-mounts are not preserved (they should be set in the <i>fstab</i> file just like in <i>/etc/fstab</i> on the host).</dd>
</dl> <h3>File chroots</h3>
<p>Chroots of type ‘file’ are files on the current filesystem containing an archive of the chroot files. They implement the <b>source chroot</b> options (see “<i>Source chroot options</i>”, below). Note that a corresponding source chroot (of type ‘file’) will be created for each chroot of this type; this is for convenient access to the source archive, e.g. for the purpose of updating. These additional options are also implemented:</p>
<dl> 
<dt>file=<i></i><i>filename</i><i></i></dt> 
<dd>The file containing the archived chroot environment (mandatory). This must be a tar (tape archive), optionally compressed with gzip, bzip2, xz, lzop or lz4. The file extensions used to determine the type are <i>.tar</i>, <i>.tar.gz</i>, <i>.tar.bz2</i>, <i>.tar.xz</i>, <i>.tar.lzop</i>, <i>.tar.lz4</i>, <i>.tgz</i>, <i>.tbz</i>, <i>.txz</i>, <i>.tzo</i> and <i>.tlz4</i>. This file must be owned by the root user, and not be writable by other. Note that zip archives are no longer supported; zip was not able to archive named pipes and device nodes, so was not suitable for archiving chroots.</dd> 
<dt>location=<i></i><i>path</i><i></i></dt> 
<dd>This is the path to the chroot <i>inside</i> the archive. For example, if the archive contains a chroot in <i>/squeeze</i>, you would specify “/squeeze” here. If the chroot is the only thing in the archive, i.e. <i>/</i> is the root filesystem for the chroot, this option should be left blank, or omitted entirely.</dd>
</dl> <h3>Loopback chroots</h3>
<p>Chroots of type ‘loopback’ are a filesystem available as a file on disk, accessed via a loopback mount. The file will be loopback mounted and unmounted on demand. Loopback chroots implement the <b>mountable chroot</b> and <b>filesystem union chroot</b> options (see “<i>Mountable chroot</i> <i>options</i>” and “<i>Filesystem Union chroot options</i>”, below), plus an additional option:</p>
<dl> 
<dt>file=<i></i><i>filename</i><i></i></dt> 
<dd>This is the filename of the file containing the filesystem, including the absolute path. For example “/srv/chroot/sid”.</dd>
</dl> <h3>Block device chroots</h3>
<p>Chroots of type ‘block-device’ are a filesystem available on an unmounted block device. The device will be mounted and unmounted on demand. Block device chroots implement the <b>mountable chroot</b> and <b>filesystem</b> <b>union chroot</b> options (see “<i>Mountable chroot options</i>” and “<i>Filesystem Union chroot options</i>”, below), plus an additional option:</p>
<dl> 
<dt>device=<i></i><i>device</i><i></i></dt> 
<dd>This is the device name of the block device, including the absolute path. For example, “/dev/sda5”.</dd>
</dl> <h3>Btrfs snapshot chroots</h3>
<p>Chroots of type ‘btrfs-snapshot’ are a Btrfs snapshot created from an existing Btrfs subvolume on a mounted Btrfs filesystem. A snapshot will be created from this source subvolume on demand at the start of a session, and then the snapshot will be mounted. At the end of the session, the snapshot will be unmounted and deleted. This chroot type implements the <b>source</b> <b>chroot</b> options (see “<i>Source chroot options</i>”, below). Note that a corresponding source chroot (of type ‘directory’) will be created for each chroot of this type; this is for convenient access to the source volume. These additional options are also implemented:</p>
<dl> 
<dt>btrfs-source-subvolume=<i></i><i>directory</i><i></i></dt> 
<dd>The directory containing the source subvolume.</dd> 
<dt>btrfs-snapshot-directory=<i></i><i>directory</i><i></i></dt> 
<dd>The directory in which to store the snapshots of the above source subvolume.</dd>
</dl> <h3>ZFS snapshot chroots</h3>
<p>Chroots of type ‘zfs-snapshot’ are a ZFS clone created from an existing ZFS dataset. A snapshot and clone will be created from this source subvolume on demand at the start of a session, and then the clone will be mounted. At the end of the session, the clone will be unmounted and the clone and snapshot will be deleted. This chroot type implements the <b>source chroot</b> options (see “<i>Source chroot options</i>”, below). Note that a corresponding source chroot (of type ‘directory’) will be created for each chroot of this type; this is for convenient access to the source volume. These additional options are also implemented:</p>
<dl> 
<dt>zfs-dataset=<i></i><i>dataset_name</i><i></i></dt> 
<dd>Name of the ZFS source dataset to use.</dd> 
<dt>zfs-snapshot-options=<i></i><i>snapshot_options</i><i></i></dt> 
<dd>Snapshot options. These are additional options to pass to zfs snapshot.</dd>
</dl> <h3>LVM snapshot chroots</h3>
<p>Chroots of type ‘lvm-snapshot’ are a filesystem available on an LVM logical volume (LV). A snapshot LV will be created from this LV on demand, and then the snapshot will be mounted. At the end of the session, the snapshot LV will be unmounted and removed.</p>
<p>LVM snapshot chroots implement the <b>source chroot</b> options (see “<i>Source chroot options</i>”, below), and all the options for ‘block-device’. Note that a corresponding source chroot (of type ‘block-device’) will be created for each chroot of this type; this is for convenient access to the source device. This additional option is also implemented:</p>
<dl> 
<dt>lvm-snapshot-options=<i></i><i>snapshot_options</i><i></i></dt> 
<dd>Snapshot options. These are additional options to pass to <a href="/docs/linux/man/8-lvcreate/">lvcreate</a>(8). For example, “-L 2g” to create a snapshot 2 GiB in size. <b>Note:</b> the LV name (<i>-n</i>), the snapshot option (<i>-s</i>) and the original LV path may not be specified here; they are set automatically by schroot.</dd>
</dl> <h3>Custom chroots</h3>
<p>Chroots of type ‘custom’ are a special type of chroot, used for implementing new types of chroot not supported by any of the above chroot types. This may be useful for implementing and testing a new chroot type without needing to write any C++ code. However, you will need to write your own setup script to do the setup work, since by itself this chroot type does very little. You will also need to add custom keys to your chroot definition for use in the setup script; unlike the configuration for the above chroot types, no validation of the options will take place unless you do it yourself in your custom setup script. These additional options are also implemented:</p>
<dl> 
<dt>custom-session-cloneable=<i></i><i>true</i><i>|</i><i>false</i><i></i></dt> 
<dd>Set whether or not sessions may be cloned using this chroot (enabled by default).</dd> 
<dt>custom-session-purgeable=<i></i><i>true</i><i>|</i><i>false</i><i></i></dt> 
<dd>Set whether or not sessions may be cloned using this chroot (disabled by default).</dd> 
<dt>custom-source-cloneable=<i></i><i>true</i><i>|</i><i>false</i><i></i></dt> 
<dd>Set whether or not source chroots may be cloned using this chroot (disabled by default).</dd>
</dl> <h3>Source chroot options</h3>
<p>The ‘btrfs-snapshot’, ‘file’ and ‘lvm-snapshot’ chroot types implement source chroots. Additionally, chroot types with union support enabled implement source chroots (see “<i>Filesystem Union chroot</i> <i>options</i>”, below). These are chroots which automatically create a copy of themselves before use, and are usually session managed. These chroots additionally provide an extra chroot in the <i>source:</i> namespace, to allow convenient access to the original (non-snapshotted) data, and to aid in chroot maintenance. I.e. for a chroot named <i>wheezy</i> (<i>chroot:wheezy</i>), a corresponding <i>source:wheezy</i> chroot will be created. For compatibility with older versions of schroot which did not support namespaces, a chroot with a <i>-source</i> suffix appended to the chroot name will be created in addition (i.e. <i>wheezy-source</i> using the above example). Note that these compatibility names will be removed in schroot 1.5.0, so the use of the <i>source:</i> namespace is preferred over the use of the <i>-source</i> suffix form. See <b>schroot</b>(1) for further details.</p>
<p>These chroots provide the following additional options:</p>
<dl> 
<dt>source-clone=<i></i><i>true</i><i>|</i><i>false</i><i></i></dt> 
<dd>Set whether the source chroot should be automatically cloned (created) for this chroot. The default is <i>true</i> to automatically clone, but if desired may be disabled by setting to <i>false</i>. If disabled, the source chroot will be inaccessible.</dd> 
<dt>source-users=<i></i><i>user1,user2,...</i><i></i></dt> 
<dd>A comma-separated list of users which are allowed access to the source chroot. If empty or omitted, no users will be allowed access. This will become the <i>users</i> option in the source chroot.</dd> 
<dt>source-groups=<i></i><i>group1,group2,...</i><i></i></dt> 
<dd>A comma-separated list of groups which are allowed access to the source chroot. If empty or omitted, no users will be allowed access. This will become the <i>groups</i> option in the source chroot.</dd> 
<dt>source-root-users=<i></i><i>user1,user2,...</i><i></i></dt> 
<dd>A comma-separated list of users which are allowed <b>password-less</b> root access to the source chroot. If empty or omitted, no users will be allowed root access without a password (but if a user is in <i>users</i>, they may gain access with a password). This will become the <i>root-users</i> option in the source chroot. See the section “<i>Security</i>” below.</dd> 
<dt>source-root-groups=<i></i><i>group1,group2,...</i><i></i></dt> 
<dd>A comma-separated list of groups which are allowed <b>password-less</b> root access to the source chroot. If empty or omitted, no users will be allowed root access without a password (but if a user's group is in <i>groups</i>, they may gain access with a password). This will become the <i>root-groups</i> option in the source chroot. See the section “<i>Security</i>” below.</dd>
</dl> <h3>Mountable chroot options</h3>
<p>The ‘block-device’, ‘loopback’ and ‘lvm-snapshot’ chroot types implement device mounting. These are chroots which require the mounting of a device in order to access the chroot. These chroots provide the following additional options:</p>
<dl> 
<dt>mount-options=<i></i><i>options</i><i></i></dt> 
<dd>Mount options for the block device. These are additional options to pass to <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8). For example, “-o atime,sync,user_xattr”.</dd> 
<dt>location=<i></i><i>path</i><i></i></dt> 
<dd>This is the path to the chroot <i>inside</i> the filesystem on the device. For example, if the filesystem contains a chroot in <i>/chroot/sid</i>, you would specify “/chroot/sid” here. If the chroot is the only thing on the filesystem, i.e. <i>/</i> is the root filesystem for the chroot, this option should be left blank, or omitted entirely.</dd>
</dl> <h3>Filesystem Union chroot options</h3>
<p>The ‘block-device’, ‘directory’ and ‘loopback’ chroot types allow for the creation of a session using filesystem unions to overlay the original filesystem with a separate writable directory. The original filesystem is read-only, with any modifications made to the filesystem made in the overlying writable directory, leaving the original filesystem unchanged. A union permits multiple sessions to access and make changes to a single chroot simultaneously, while keeping the changes private to each session. To enable this feature, set <i>union-type</i> to any supported value. If enabled, the chroot will also be a <b>source chroot</b>, which will provide additional options (see “<i>Source chroot options</i>”, above). All entries are optional.</p>
<dl> 
<dt>union-type=<i></i><i>type</i><i></i></dt> 
<dd>Set the union filesystem type. Currently supported filesystems are ‘aufs’, ‘overlayfs’, ‘overlay’ (as of Linux 4.0+) and ‘unionfs’. The default is ‘none’, which disables this feature.</dd> 
<dt>union-mount-options=<i></i><i>options</i><i></i></dt> 
<dd>Union filesystem mount options (branch configuration), used for mounting the union filesystem specified with <i>union-type</i>. This replaces the complete “-o” string for mount and allows for the creation of complex filesystem unions. Note that ‘aufs’, ‘overlayfs’ and ‘unionfs’ each have different supported mount options. <b>Note:</b> One can use the variables “${CHROOT_UNION_OVERLAY_DIRECTORY}” and “${CHROOT_UNION_UNDERLAY_DIRECTORY}” to refer to the writable overlay session directory and read-only underlying directory which are to form the union. See <b>schroot-setup</b>(5) for a complete variable list.</dd> 
<dt>union-overlay-directory<i></i><i>=directory</i><i></i></dt> 
<dd>Specify the directory where the writeable overlay session directories will be created. The default is ‘/var/lib/schroot/union/overlay’.</dd> 
<dt>union-underlay-directory<i></i><i>=directory</i><i></i></dt> 
<dd>Specify the directory where the read-only underlying directories will be created. The default is ‘/var/lib/schroot/union/underlay’.</dd>
</dl> <h3>Customisation</h3>
<p>In addition to the configuration keys listed above, it is possible to add custom keys. These keys will be used to add additional environment variables to the setup script environment when setup scripts are run. The only restriction is that the key name consists only of alphanumeric characters and hyphens, begins with an alphabet character and contains at least one period. That is to say, that it matches the extended regular expression “^([a-z][a-z0-9]*\.)+[a-z][a-z0-9-]*$”.</p>
<p>For example:</p> <pre>debian.apt-update=true
debian.distribution=unstable
</pre> <p>would set the following environment:</p> <pre>DEBIAN_APT_UPDATE=true
DEBIAN_DISTRIBUTION=unstable
</pre> <p>Note that it is an error to use different key names which would set the same environment variable by mixing periods and hyphens.</p>
<p>Custom configuration keys may also be modified at runtime using the <i>--option</i> option. However, for security, only selected keys may be modified. These keys are specified using the following options:</p>
<dl> 
<dt>user-modifiable-keys=<i></i><i>key1,key2,..</i><i></i></dt> 
<dd>Set the keys which users may modify using <i>--option</i>.</dd> 
<dt>root-modifiable-keys=<i></i><i>key1,key2,..</i><i> Set the keys which the</i></dt> 
<dd>root user may modify using <i>--option</i>. Note that the root user may use the keys specified in <i>user-modifiable-keys</i> in addition to those specified here.</dd>
</dl> <h3>Localisation</h3>
<p>Some keys may be localised in multiple languages. This is achieved by adding the locale name in square brackets after the key name. For example:</p> <pre>description[en_GB]=<i>British English translation</i>
</pre> <p>This will localise the <i>description</i> key for the en_GB locale.</p> <pre>description[fr]=<i>French translation</i>
</pre> <p>This will localise the <i>description</i> key for all French locales.</p> <h2>CHROOT NAMES</h2>
<p>A number of characters or words are not permitted in a chroot name, session name or configuration filename. The name must begin with a lowercase or an uppercase letter, or a digit. The remaining characters may additionally be dash (‘-’), period (‘.’), or underscore (‘_’).</p>
<p>The rationale for these restrictions is as follows:</p>
<dl> 
<dt>Generic</dt> 
<dd>Unfortunately, not all the places that deal with chroot names can handle non-printable and other characters properly, and it's hard to update all of them. This is mostly about the various shell scripts where it's also unwise to assume authors always create safe code.</dd> 
<dt>‘<b>dpkg-old</b>’</dt> 
 
<dt>‘<b>dpkg-dist</b>’</dt> 
 
<dt>‘<b>dpkg-new</b>’</dt> 
 
<dt>‘<b>dpkg-tmp</b>’</dt> 
<dd>These names may not appear at the end of a name. These are saved copies of conffiles used by the dpkg package manager, and will be ignored.</dd>
</dl> <h2>SECURITY</h2> <h3>Untrusted users</h3>
<p>Note that giving untrusted users root access to chroots is a <b>serious</b> <b>security risk</b>! Although the untrusted user will only have root access to files inside the chroot, in practice there are many obvious ways of breaking out of the chroot and of disrupting services on the host system. As always, this boils down to <i>trust</i>.</p>
<p><b>Do not give chroot root access to users you would not trust</b> <b>with root access to the host system.</b></p> <h3>Profiles</h3>
<p>Depending upon which profile you have configured with the <i>script-config</i> option, different filesystems will be mounted inside the chroot, and different files will be copied into the chroot from the host. Some profiles will mount the host's <i>/dev</i>, while others will not. Some profiles also bind mount additional parts of the host filesystem in order to allow use of certain features, including user's home directories and specific parts of <i>/var</i>. Check the profile's <i>fstab</i> file to be certain of what will be mounted, and the other profile files to see which files and system databases will be copied into the chroot. Choose a different profile or edit the files to further restrict what is made available inside the chroot.</p>
<p>There is a tradeoff between security (keeping the chroot as minimal as possible) and usability (which sometimes requires access to parts of the host filesystem). The different profiles make different tradeoffs, and it is important that you assess which meets the security/usability tradeoff you require.</p> <h2>EXAMPLE</h2>
<pre># Sample configuration
[sid]
type=plain
description=Debian unstable
description[fr_FR]=Debian instable
directory=/srv/chroot/sid
priority=3
users=jim
groups=sbuild
root-users=rleigh
aliases=unstable,default
[etch]
type=block-device
description=Debian testing (32-bit)
priority=2
groups=users
#groups=sbuild-security
aliases=testing
device=/dev/hda_vg/etch_chroot
mount-options=-o atime
personality=linux32
[sid-file]
type=file
description=Debian sid file-based chroot
priority=3
groups=sbuild
file=/srv/chroots/sid.tar.gz
[sid-snapshot]
type=lvm-snapshot
description=Debian unstable LVM snapshot
priority=3
groups=sbuild
users=rleigh
source-root-users=rleigh
source-root-groups=admin
device=/dev/hda_vg/sid_chroot
mount-options=-o atime,sync,user_xattr
lvm-snapshot-options=--size 2G
</pre> <h2>FILES</h2> <h3>Chroot definitions</h3>
<dl> 
<dt><b><i>/etc/schroot/schroot.conf</i></b></dt> 
<dd>The system-wide chroot definition file. This file must be owned by the root user, and not be writable by other.</dd> 
<dt><b><i>/etc/schroot/chroot.d</i></b></dt> 
<dd>Additional chroot definitions may be placed in files under this directory. They are treated in exactly that same manner as <i>/etc/schroot/schroot.conf</i>. Each file may contain one or more chroot definitions.</dd>
</dl> <h3>Setup script configuration</h3>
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
</dl> <h2>AUTHORS</h2>
<p>Roger Leigh.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2012 Roger Leigh &lt;rleigh@codelibre.net&gt;</p>
<p><b>schroot</b> is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><b>sbuild</b>(1), <b>schroot</b>(1), <b>schroot-script-config</b>(5), <b>schroot-faq</b>(7), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8).</p>
