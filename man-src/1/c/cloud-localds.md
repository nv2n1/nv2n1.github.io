---
title: "cloud-localds(1)"
name: "cloud-localds"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cloud-localds/"
description: "cloud-localds – create a disk for cloud-init to utilize nocloud"
---

<p>cloud-localds – create a disk for cloud-init to utilize nocloud</p> <h2>SYNOPSIS</h2>
<pre><code>cloud-localds [options] output user-data [meta-data]</code></pre><h2>DESCRIPTION</h2>
<p><b>cloud-localds</b> creates a disk-image with user-data and/or meta-data for <b>cloud-init</b>(1). user-data can contain everything which is supported by <b>cloud-init</b>(1)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--disk_format</b>=<i>DISKFORMAT</i></dt> 
<dd>Disk format to output. See <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1) for allowed disk formats. Default is raw.  </dd> 
<dt><b>-f</b>, <b>--filesystem</b>=<i>FORMAT</i></dt> 
<dd>Filesystem format. Allowed formats are vfat and iso. Default is iso9660.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show usage.  </dd> 
<dt><b>-i</b>, <b>--interfaces</b></dt> 
<dd>Write network interfaces file into metadata.  </dd> 
<dt><b>-m</b>, <b>--dsmode</b>=<i>MODE</i></dt> 
<dd>Add dsmode to the metadata. Allowed are local or net. Default in <b>cloud-init</b>(1) is net.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>This example creates a disk image with user-data which can be used to start a cloud image which supports <b>cloud-init</b>(1).</p>

<dl> 
<dt>Create some user-data:</dt> 

</dl>
 <pre>cat &gt; my-user-data &lt;&lt;EOF
password: passw0rd
chpasswd: { expire: False }
ssh_pwauth: True
EOF</pre> 
<dl> 
<dt>Create the disk image which contains the user-data:</dt> 

</dl>
 <pre>cloud-localds my-seed.img my-user-data</pre> 
<dl> 
<dt>Boot the cloud-image:</dt> 

</dl>
 <pre>qemu -net nic -net user -hda cloud-image.img -hdb my-seed.img -m 512</pre> 
<p>cloud-image.img is a image which supports <b>cloud-init</b>(1) during the boot process.</p>
 <h2>SEE ALSO</h2>
<p><b>cloud-init</b>(1), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1), <b><a href="/docs/linux/man/1-qemu/">qemu</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>This manpage was written by Thomas Bechtold &lt;thomasbechtold@jpberlin.de&gt; for Debian systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.</p>
