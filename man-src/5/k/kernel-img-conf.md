---
title: "kernel-img.conf(5)"
name: "kernel-img-conf"
section: "5"
letter: "k"
url: "/docs/linux/man/5-kernel-img-conf/"
description: "kernel-img.conf – configuration file for Linux kernel packages"
---

<p>kernel-img.conf – configuration file for Linux kernel packages</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/kernel-img.conf</code></pre><h2>DESCRIPTION</h2>
<p>The file <i>/etc/kernel-img.conf</i> is used by the kernel package installation and removal process to allow local options for handling some aspects of the installation.</p>
<p>Not all kernel image package creators support this file:</p>
<table> <tr> <td><b>Package creator</b></td> <td><b>Status</b></td> </tr> <tr> <td>Debian linux source package</td> <td>supported</td> </tr> <tr> <td>Ubuntu linux source package</td> <td>supported</td> </tr> <tr> <td>make deb-pkg</td> <td>ignored</td> </tr>
</table>
<p>The format of the file is a simple <i>VAR</i><b>=</b><i>VALUE</i> pair. Boolean values may be specified as <i>Yes</i>, <i>True</i>, <i>1</i>, and <i>No</i>, <i>False</i>, <i>0</i>, and are case insensitive. This file is automatically created by the installation script in certain circumstances.</p>
<p>At the moment, the user modifiable variables supported are:</p>
<dl> 
<dt><b>do_symlinks</b></dt> 
<dd>If set, the postinst and postrm scripts will maintain symlinks to default kernel and initramfs images, as described in <i>linux-update-symlinks</i>(8). This variable is set by default.</dd> 
<dt><b>image_dest</b></dt> 
<dd>Set this variable to the directory in which symlinks to the default kernel and initramfs images should be maintained. The default value is <i>/</i>.</dd> 
<dt><b>link_in_boot</b></dt> 
<dd>If set, this has the same effect as <i>image_dest = /boot</i> and overrides any other setting of <b>image_dest</b>. This variable is unset by default.</dd>
</dl> <h2>FILES</h2>
<p>The file described here is <i>/etc/kernel-img.conf</i>.</p> <h2>SEE ALSO</h2>
<p><b>linux-update-symlinks</b>(8)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Manoj Srivastava &lt;srivasta@debian.org&gt; and Ben Hutchings &lt;benh@debian.org&gt; for the Debian GNU/Linux system.</p>
