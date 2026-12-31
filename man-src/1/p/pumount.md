---

title: "pumount(1)"
name: "pumount"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pumount/"
description: "pumount – umount arbitrary hotpluggable devices as normal user"
---

<p>pumount – umount arbitrary hotpluggable devices as normal user</p>
 <h2>SYNOPSIS</h2>
<pre><code>pumount [ options ] device</code></pre><h2>DESCRIPTION</h2>
<p>pumount is a wrapper around the standard umount program which permits normal users to umount removable devices without a matching /etc/fstab entry.</p>
<p>pumount also supports encrypted devices which use dm-crypt and have LUKS metadata. If a LUKS-capable <b>cryptsetup</b> is installed, pumount will umount the mapped device instead and call cryptsetup to close the decrypted device afterwards.</p>
<p><b>pumount</b> expects the <i>device</i> as its only argument. This will umount <i>device</i> from a directory below /media if policy is met (see below).</p>
<p>Please note that, as with <b>pmount</b>, you can use labels and uuids as described in <b>fstab</b> (5) for devices present in <i>/etc/fstab</i>. In this case, the device name need to match exactly the corresponding entry in <i>/etc/fstab</i>, including the <i>LABEL=</i> or <i>UUID=</i> part.</p>

<p><b>Important note for Debian:</b> The permission to execute pumount is restricted to members of the system group <b>plugdev. Please add all desktop users who shall be able to use</b> pmount to this group by executing</p>

<dl> 
 
<dd><b>adduser <i>user </i><b>plugdev</b></b></dd>
</dl>
<p>(as root).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l, --lazy</b></dt> 
<dd>Lazy unmount. Detach the filesystem from the filesystem hierarchy now, and cleanup all references to the filesystem as soon as it is not busy anymore. (Requires kernel 2.4.11 or later.) <b>IMPORTANT NOTES</b> This option should not be used unless you <b>really</b> know what you are doing, as chances are high that it will result in data loss on the removable drive. Please run <b>pumount</b> manually and wait until it finishes. In addition, <b>pumount</b> will not <i>luksClose</i> a device which was unmounted lazily.  </dd> 
<dt><b>--luks-force</b></dt> 
<dd>Normally, <b>pumount</b> will not <i>luksClose</i> (see <i>cryptsetup</i>(1)) a device <b>pmount</b> did not open. However, you can bypass this restriction with this flag. You probably will need it if you did mess around with the <i>/var/lock/pmount_luks</i> directory.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print a help message and exit successfully.  </dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Enable verbose debug messages.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print the current version number and exit successfully.  </dd>
</dl> <h2>POLICY</h2>
<p>The umount will succeed if all of the following conditions are met:</p>

<ul> <li><i>device</i> is a block device in /dev/ (it does not need to exist if <b>-l</b> is supplied)</li> <li><i>device</i> is not in /etc/fstab (if it is, pmount executes <b> umount </b><i> device</i> as the calling user to handle this transparently)</li> <li><i>device</i> is mounted according to /etc/mtab and /proc/mounts with the calling user's uid</li> <li>mount point is in /media  </li>
</ul> <h2>PUMOUNT AND MISSING DEVICES</h2>
<p><b>pumount</b> now supports unmounting devices that have gone missing for some reason, such as a brutal removal of the device, or a kernel/hardware problem. Just specify the mount point as argument for <b>pumount.</b></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmount/">pmount</a></b>(1), <b>cryptsetup</b>(1), <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p><b>pmount</b> is developed by Martin Pitt &lt;martin.pitt@canonical.com&gt;.</p>
