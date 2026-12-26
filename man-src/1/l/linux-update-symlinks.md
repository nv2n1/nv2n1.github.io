---

title: "linux-update-symlinks(1)"
name: "linux-update-symlinks"
section: "1"
letter: "l"
url: "/docs/linux/man/1-linux-update-symlinks/"
description: "linux-update-symlinks – maintain symlinks to default kernel and initramfs"
---

<p>linux-update-symlinks – maintain symlinks to default kernel and initramfs</p>
 <h2>SYNOPSIS</h2>
<pre><code>linux-update-symlinks {install|upgrade|remove}
    KERNEL-VER IMAGE-PATH</code></pre><h2>DESCRIPTION</h2>
<p><b>linux-update-symlinks</b> is intended to be called from the postinst and postrm maintainer scripts of Linux kernel packages. The postinst script must pass the first argument <b>install</b> or <b>upgrade</b> depending on whether a fresh installation or an upgrade has taken place.</p>
<p>The <i>KERNEL-VER</i> argument must be the kernel version string as shown by <b>uname -r</b> and used in filenames, not the package version.</p>
<p>The <i>IMAGE-PATH</i> argument must be the absolute filename of the kernel image.</p>
<p>By default, this command maintains symlinks in the root directory. This behaviour can be modified by settings in <i>/etc/kernel-img.conf</i>:</p>
<dl> 
<dt><b>image_dest</b></dt> 
<dd>Specifies the directory in which to maintain symlinks</dd> 
<dt><b>link_in_boot</b></dt> 
<dd>If set to a true value, specifies that the directory is <i>/boot</i></dd> 
<dt><b>do_symlinks</b></dt> 
<dd>If set to a false value, disables maintenance of symlinks</dd>
</dl>
<p>The symlinks for the primary default kernel version are named <i>vmlinuz</i> or <i>vmlinux</i> (depending on whether the architecture normally uses compressed kernel images) and <i>initrd.img</i> (if it uses an initramfs). The symlinks for the secondary default have the same names with the suffix <i>.old</i>.</p>
<p>If symlink maintenance is disabled, <b>linux-update-symlinks</b> does nothing, successfully. Otherwise it makes a list of kernel versions in decreasing order of priority:</p>
<ul> <li>The given <i>KERNEL-VER</i>, if the first argument is <b>install</b></li> <li>The current primary default version, if it exists and is not already listed</li> <li>The current secondary default version, if it exists and is not already listed</li> <li>All other versions whose files are installed, excluding the specified <i>KERNEL-VER</i> if the first argument is <b>remove</b>, in decreasing version order</li>
</ul>
<p>The top two entries on the list are the new primary and secondary default versions, and it updates the symlinks accordingly. In case there is only one entry, this is both the primary and secondary default version. If there are no entries, there are no default versions and it removes the default symlinks.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>INITRD</b></dt> 
<dd>When the first argument is <b>install</b> or <b>upgrade</b>, <b>linux-update-symlinks</b> assumes that the given <i>KERNEL-VER</i> will use an initramfs unless this variable is set to <b>No</b>.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/boot/initrd.img-</i>*</dt> 
<dd>Installed initramfs images</dd> 
<dt><i>/boot/vmlinuz-</i>* | <i>/boot/vmlinux-</i>*</dt> 
<dd>Installed kernel images</dd> 
<dt><i>/etc/kernel-img.conf</i></dt> 
<dd>Configuration file specifying whether and where to create symlinks</dd> 
<dt><i>/initrd.img</i></dt> 
<dd>Symlink to the initramfs image for the primary default version</dd> 
<dt><i>/initrd.img.old</i></dt> 
<dd>Symlink to the initramfs image for the secondary default version</dd> 
<dt><i>/vmlinuz</i> | <i>/vmlinux</i></dt> 
<dd>Symlink to the kernel image for the primary default version</dd> 
<dt><i>/vmlinuz.old</i> | <i>/vmlinux.old</i></dt> 
<dd>Symlink to the kernel image for the secondary default version  </dd>
</dl> <h2>AUTHOR</h2>
<p><b>linux-update-symlinks</b> and this manual page were written by Ben Hutchings as part of the Debian <b>linux-base</b> package.</p>
 <h2>SEE ALSO</h2>
<p><i>kernel-img.conf</i>(5), <i><a href="/docs/linux/man/1-linux-version/">linux-version</a></i>(1).</p>
