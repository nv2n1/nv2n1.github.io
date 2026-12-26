---
title: "update-initramfs(8)"
name: "update-initramfs"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-initramfs/"
description: "update-initramfs – generate an initramfs image"
---

<p>update-initramfs – generate an initramfs image</p>
 <h2>SYNOPSIS</h2>
<pre><code>update-initramfs {-c|-d|-u} [-k
    version] [-v] [-b directory] [-s
    timestamp]
  
  update-initramfs --version
  
  update-initramfs -h</code></pre><h2>DESCRIPTION</h2>
<p>The <b>update-initramfs</b> script manages your initramfs images on your local box. It keeps track of the existing initramfs archives in /boot. There are three modes of operation create, update or delete. You must at least specify one of those modes.</p>
<p>The initramfs is a gzipped cpio archive. At boot time, the kernel unpacks that archive into RAM disk, mounts and uses it as initial root file system. All finding of the root device happens in this early userspace.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-k </b><i> version</i></dt> 
<dd>Set the specific kernel version for whom the initramfs will be generated. For example the output of uname -r for your currently running kernel. This argument is optional for update. The default is the latest kernel version. <p>The use of &quot;all&quot; for the <i>version</i> string specifies that <b>update-initramfs</b> should operate on all installed kernel versions (with <b>-c</b>), or on all installed kernel versions that already have an initramfs (with <b>-d</b> or <b>-u</b>).</p>  </dd> 
<dt><b>-c</b></dt> 
<dd>This mode creates a new initramfs.  </dd> 
<dt><b>-u</b></dt> 
<dd>This mode updates an existing initramfs.  </dd> 
<dt><b>-d</b></dt> 
<dd>This mode deletes an existing initramfs.  </dd> 
<dt><b>-v</b></dt> 
<dd>This option increases the amount of information you are given during the chosen action.  </dd> 
<dt><b>-b </b><i> directory</i></dt> 
<dd>Set an different bootdir for the image creation.  </dd> 
<dt><b>-s </b><i> timestamp</i></dt> 
<dd>This parameter sets a Unix time stamp (seconds since 1970) for the update mode. An existing initramfs will only be updated if it is not newer than the specified Unix time stamp. This parameter will be ignored if set to an empty string.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print the version information of the underlying initrd generation tool and exit.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a short help page describing the available options in <b>update-initramfs.</b>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Update the initramfs of the newest kernel:</p>

<p><b>update-initramfs -u</b></p>

<p>Create the initramfs for a specific kernel:</p>

<p><b>update-initramfs -c -k 6.8.0-52-generic</b></p>
 <h2>FILES</h2>
<p>/etc/initramfs-tools/update-initramfs.conf</p>
 <h2>AUTHOR</h2>
<p>The original update-initramfs command was part of initramfs-tools which was written by Maximilian Attems &lt;maks@debian.org&gt;, Jeff Bailey &lt;jbailey@raspberryginger.com&gt; and numerous others. This update-initramfs command has been adapted for dracut by Benjamin Drung &lt;bdrung@debian.org&gt;.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-dracut/">dracut</a></i>(8), <i><a href="/docs/linux/man/7-dracut-cmdline/">dracut.cmdline</a></i>(7), <i><a href="/docs/linux/man/5-dracut-conf/">dracut.conf</a></i>(5), <i><a href="/docs/linux/man/1-lsinitrd/">lsinitrd</a></i>(1).</p>
