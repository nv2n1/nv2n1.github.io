---
title: "mkinitramfs(8)"
name: "mkinitramfs"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mkinitramfs/"
description: "mkinitramfs – low-level tool for generating an initramfs image"
---

<p>mkinitramfs – low-level tool for generating an initramfs image</p>
 <h2>SYNOPSIS</h2>
<pre><code>mkinitramfs [option]... -o outfile [version]
mkinitramfs --version
mkinitramfs -h</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mkinitramfs</b> script generates an initramfs image. The initramfs is a compressed cpio archive. The archive can be used on a different box of the same arch with the corresponding Linux kernel. <b>mkinitramfs</b> is meant for advanced usage. On your local box <b>update-initramfs</b> calls <b>mkinitramfs</b> with the relevant parameters. <b>update-initramfs</b> keeps sha1sum of generated initramfs. It takes care to generate backups and eventually runs the bootloader.</p>
<p>At boot time, the kernel unpacks that archive into RAM disk, mounts and uses it as initial root file system. All finding of the root device happens in this early userspace.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c </b><i> compress</i></dt> 
<dd>Override the <b>COMPRESS</b> setting in <i>initramfs.conf</i>.  </dd> 
<dt><b>-d </b><i> confdir</i></dt> 
<dd>Set an alternate configuration directory.  </dd> 
<dt><b>-k</b></dt> 
<dd>Keep the temporary directory used to make the image.  </dd> 
<dt><b>-l </b><i> compresslevel</i></dt> 
<dd>Override the <b>COMPRESSLEVEL</b> setting in <i>initramfs.conf</i>.  </dd> 
<dt><b>-m </b><i> modules</i></dt> 
<dd>Override the <b>MODULES</b> setting in <i>initramfs.conf</i>.  </dd> 
<dt><b>-o </b><i> outfile</i></dt> 
<dd>Write the image to <i>outfile</i>.  </dd> 
<dt><b>-r </b><i> root</i></dt> 
<dd>Override the <b>ROOT</b> setting in <i>initramfs.conf</i>.  </dd> 
<dt><b>-v</b></dt> 
<dd>Set the verbose mode output.  </dd> 
<dt><i>version</i></dt> 
<dd>Set the kernel version of the initramfs image (defaults to the running kernel).  </dd> 
<dt><b>--version</b></dt> 
<dd>Display version information and exit.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>mkinitramfs</b> honours the <b>TMPDIR</b> environment variable. If set, it uses subdirectories in the given directory to create its temporary working directories. Else it uses <i>/var/tmp</i> as default value for that purpose. The given directory should be on a filesystem which allows the execution of files stored there, i.e. should not be mounted with the <b>noexec</b> mount option.</p>
<p>If <b>SOURCE_DATE_EPOCH</b> is set, <b>mkinitramfs</b> attempts to generate a reproducible initramfs image.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/etc/initramfs-tools/initramfs.conf</i></dt> 
<dd>The default configuration file for the script. See <b><a href="/docs/linux/man/5-initramfs-conf/">initramfs.conf</a></b>(5) for a description of the available configuration parameter.  </dd> 
<dt><i>/etc/initramfs-tools/modules</i></dt> 
<dd>Specified modules will be put in the generated image and loaded when the system boots. The format - one per line - is identical to that of <i>/etc/modules,</i> which is described in <b><a href="/docs/linux/man/5-modules/">modules</a></b>(5).  </dd> 
<dt><i>/etc/initramfs-tools/conf.d</i></dt> 
<dd>The conf.d directory allows one to hardcode bootargs at initramfs build time via config snippets. This allows one to set ROOT or RESUME. This is especially useful for bootloaders, which do not pass an root bootarg.  </dd> 
<dt><i>/etc/initramfs-tools/DSDT.aml</i></dt> 
<dd>If this file exists, it will be appended to the initramfs in a way that causes it to be loaded by ACPI.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Create an initramfs for current running kernel:</p>

<p><b>mkinitramfs -o ~/tmp/initramfs-$(uname -r)</b></p>
<p>Create an initramfs for specific kernel and keep builddirs:</p>

<p><b>mkinitramfs -k -o ~/tmp/initramfs-2.6.21-686 2.6.21-686</b></p>
<p>Debug initramfs creation (check out written logfile)</p>
<p><b>sh -x mkinitramfs -o ~/tmp/initramfs-$(uname -r) 2&gt; ~/tmp/log</b></p>
 <h2>AUTHOR</h2>
<p>The initramfs-tools are written by Maximilian Attems &lt;maks@debian.org&gt;, Jeff Bailey &lt;jbailey@raspberryginger.com&gt; and numerous others.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-initramfs-conf/">initramfs.conf</a></i>(5), <i><a href="/docs/linux/man/7-initramfs-tools/">initramfs-tools</a></i>(7), <i><a href="/docs/linux/man/8-update-initramfs/">update-initramfs</a></i>(8), <i><a href="/docs/linux/man/8-lsinitramfs/">lsinitramfs</a></i>(8), <i><a href="/docs/linux/man/8-unmkinitramfs/">unmkinitramfs</a></i>(8).</p>
