---

title: "pmount(1)"
name: "pmount"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmount/"
description: "pmount – mount arbitrary hotpluggable devices as normal user"
---

<p>pmount – mount arbitrary hotpluggable devices as normal user</p>
 <h2>SYNOPSIS</h2>
<p>pmount [ options ] device</p><p>pmount [ options ] device label</p><p>pmount --lock [ options ] device pid</p><p>pmount --unlock [ options ] device pid</p><p>pmount</p><h2>DESCRIPTION</h2>
<p>pmount (&quot;policy mount&quot;) is a wrapper around the standard mount program which permits normal users to mount removable devices without a matching /etc/fstab entry.</p>
<p>pmount also supports encrypted devices which use dm-crypt and have LUKS metadata. If a LUKS-capable <b>cryptsetup</b> is installed, pmount will use it to decrypt the device first and mount the mapped unencrypted device instead.</p>
<p><b>pmount</b> is invoked like this:</p>
<p><b>pmount</b> <i>device</i> [ <i>label</i> ]</p>
<p>This will mount <i>device</i> to a directory below /media if policy is met (see below). If <i>label</i> is given, the mount point will be /media/label, otherwise it will be /media/device.</p>
<p>The device will be mounted with the following flags: async,atime,nodev,noexec,noauto,nosuid,user,rw</p>
<p>Some applications like CD burners modify a raw device which must not be mounted while the burning process is in progress. To prevent automatic mounting, pmount offers a locking mechanism: <b>pmount --lock</b> <i>device pid</i> will prevent the pmounting of <i>device</i> until it is unlocked again using <b>pmount --unlock</b> <i>device pid. The process id</i> <i>pid</i> assigns the lock to a particular process; this allows one to lock a device by several processes.</p>
<p>During mount, the list of locks is cleaned, i. e. all locks whose associated process does not exist any more are removed. This prevents forgotten indefinite locks from crashed programs.</p>
<p>Running <b>pmount</b> without arguments prints the list of mounted removable devices, a bit in the fashion of <b>mount</b> (1).</p>
<p>Please note that you can use labels and uuids as described in <b>fstab</b> (5) for devices present in <i>/etc/fstab</i>. In this case, the device name need to match exactly the corresponding entry in <i>/etc/fstab</i>, including the <i>LABEL=</i> or <i>UUID=</i> part.</p>

<p><b>Important note for Debian:</b> The permission to execute pmount is restricted to members of the system group <b>plugdev. Please add all desktop users who shall be able to use</b> pmount to this group by executing</p>

<dl> 
 
<dd><b>adduser <i>user </i><b>plugdev</b></b></dd>
</dl>
<p>(as root).</p>
 <h2>POLICY</h2>
<p>The mount will succeed if all of the following conditions are met:</p>

<ul> <li><i>device</i> is a block device in /dev/</li> <li><i>device</i> is not in /etc/fstab (if it is, pmount executes <b> mount </b><i></i> <i>device</i> as the calling user to handle this transparently). See below for more details.</li> <li><i>device</i> is not already mounted according to /etc/mtab and /proc/mounts</li> <li>if the mount point already exists, there is no device already mounted at it and the directory is empty</li> <li><i>device</i> is removable (USB, FireWire, or MMC device, or <b>/sys/block/</b><i>drive</i><b>/removable</b> is 1) or whitelisted in <b>/etc/pmount.allow.</b></li> <li><i>device</i> is not locked  </li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r, --read-only</b></dt> 
<dd>Force the device to be mounted read only. If neither -r nor -w is specified, the kernel will choose an appropriate default.  </dd> 
<dt><b>-w, --read-write</b></dt> 
<dd>Force the device to be mounted read/write. If neither -r nor -w is specified, the kernel will choose an appropriate default.  </dd> 
<dt><b>-s, --sync</b></dt> 
<dd>Mount the device with the <b>sync</b> option, i. e. without write caching. Default is <b>async</b> (write-back). With this option, write operations are much slower and due to the massive increase of updates of inode/FAT structures, flash devices may suffer heavily if you write large files. This option is intended to make it safe to just rip out USB drives without proper unmounting.  </dd> 
<dt><b>-A, --noatime</b></dt> 
<dd>Mount the device with the <b>noatime</b> option. Default is <b>atime.</b>  </dd> 
<dt><b>-e, --exec</b></dt> 
<dd>Mount the device with the <b>exec</b> option. Default is <b>noexec.</b>  </dd> 
<dt><b>-t <i>filesystem</i>, <b>--type </b><i>filesystem</i></b></dt> 
<dd>Mount as specified file system type. The file system type is automatically determined if this option is not given. See at the bottom for a list of currently supported filesystems.  </dd> 
<dt><b>-c <i>charset</i>, <b>--charset </b><i>charset</i></b></dt> 
<dd>Use given I/O character set (default: <b>utf8</b> if called in an UTF-8 locale, otherwise mount default). This corresponds with the mount option <b>iocharset (or</b> <b>nls</b> for NTFS). This option is ignored for file systems that do not support setting the character set (see <b>mount</b> (8) for details). <b>Important note:</b> <b>pmount</b> will now mount VFAT filesystems with <i>iocharset=iso8859-1</i> as <i>iocharset=utf8</i> currently makes the filesystem case-sensitive (which is pretty bad...).  </dd> 
<dt><b>-u <i>umask</i>, <b>--umask </b><i>umask</i></b></dt> 
<dd>Use specified umask instead of the default one. For UDF, the default is '000', for VFAT and NTFS the default is '077'. This value is ignored for file systems which do not support setting an umask. Note that you can use a value of 077 to forbid anyone else to read/write the files, 027 to allow your group to read the files and 022 to allow anyone to read the files (but only you can write).  </dd> 
<dt><b><b>--dmask </b><i>dmask</i></b></dt> 
 
<dt><b><b>--fmask </b><i>fmask</i></b></dt> 
<dd>Some filesystems (essentially VFAT and HFS) supports separate <i>umasks</i> (see the <i>-u</i> option just above) for directories and files, to avoid the annoying effect of having all files executable. For these filesystems, you can specify separately the masks using these options. By default, <i>fmask</i> is <i>umask</i> without all executable permissions and <i>dmask</i> is <i>umask</i>. Most of the times, these settings should just do what you want, so there should be seldom any need for using directly the <i>--fmask</i> and <i>--dmask</i> options.  </dd> 
<dt><b>-p</b><i> file</i><b> --passphrase</b><i> file</i></dt> 
<dd>If the device is encrypted (dm-crypt with LUKS metadata), read the passphrase from specified <i>file</i> instead of prompting at the terminal.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print a help message and exit successfully.  </dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Enable verbose debug messages.  </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print the current version number and exit successfully.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/pmount.allow</b></dt> 
<dd>List of devices (one device per line) which are additionally permitted for pmounting. Globs, such as <i>/dev/sda[123]</i> are permitted. See see <b>glob</b> (7) for a more complete syntax.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pumount/">pumount</a></b>(1), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p>
 <h2>SUPPORTED FILESYSTEMS</h2>
<p>For now, <b>pmount</b> supports the following filesystems: <i>udf</i>, <i>iso9660</i>, <i>vfat</i>, <i>ntfs</i>, <i>hfsplus</i>, <i>hfs</i>, <i>ext3</i>, <i>ext2</i>, <i>ext4</i>, <i>reiserfs</i>, <i>reiser4</i>, <i>xfs</i>, <i>jfs</i> and <i>omfs</i>. They are tried sequentially in that exact order when the filesystem is not specified.</p>
<p>Additionally, <b>pmount</b> supports the filesystem types <i>ntfs-fuse</i> and <i>ntfs-3g</i> to mount NTFS volumes respectively with <b>ntfsmount</b> (1) or <b>ntfs-3g</b> (1). If the file <i>/sbin/mount.ntfs-3g</i> is found, then <b>pmount</b> will mount NTFS filestystems with type <i>ntfs-3g</i> rather than plain <i>ntfs</i>. To disable this behavior, just specify <i>-t ntfs</i> on the command-line, as this happens only for autodetection.</p>
 <h2>MORE ABOUT FSTAB</h2>
<p><b>pmount</b> now fully resolve all symlinks both in its input and in the <i>/etc/fstab</i> file, which means that if <i>/dev/cdrom</i> is a symlink to <i>/dev/hdc</i> and you try to mount <i>/dev/hdc</i> directly, <b>pmount</b> will delegate this to <b><a href="/docs/linux/man/1-mount/">mount</a></b>(1). This is a feature, and it contrasts with previous unclear behavior of <b>pmount</b> about symlinks in <i>/etc/fstab</i>.</p>
 <h2>KNOWN ISSUES</h2>
<p>Though we believe <b>pmount</b> is pretty much free from security problems, there are quite a few glitches that probably will never be fixed.</p>

<dl> 
<dt>•</dt> 
<dd><b>pmount</b> needs to try several different times to mount to get the filesystem right in the end; it is vital that <b>pmount</b> does know which precise filesystem to mount in order to give it the right options not to cause security holes. This is rather different from the behaviour of <b>mount</b> with the <i>-t auto</i> options, which can have a look at the device it is trying to mount and find out what its filesystem is. <b>pmount</b> will never try to open a device and look at it to find out which filesystem it is, as it might open quite a few security holes. Moreover, the order in which the filesystems are tried are what we could call the most commonly used filesystems on removable media. This order is unlikely to change as well. In particular, that means that when you mount an <i>ext3</i> filesystem using <b>pmount</b>, you might get a lot of fs-related kernel error messages. Sorry !</dd>
</dl>
<p><b>NOTE:</b> Starting from version <i>0.9.17</i>, <b>pmount</b> uses the same mechanism as <b>mount</b> (1) to autodetect the filesystem type, so this kind of problems should not happen anymore.</p>

 <h2>AUTHOR</h2>
<p><b>pmount</b> was originally developed by Martin Pitt &lt;martin.pitt@canonical.com&gt;. It is now maintained by Vincent Fourmond &lt;fourmond@debian.org&gt;.</p>
