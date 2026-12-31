---

title: "grub-mount(1)"
name: "grub-mount"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grub-mount/"
description: "grub-mount – export GRUB filesystem with FUSE"
---

<p>grub-mount – export GRUB filesystem with FUSE</p> <h2>SYNOPSIS</h2>
<pre><code>grub-mount [OPTION...] IMAGE1 [IMAGE2 ...] MOUNTPOINT</code></pre><h2>DESCRIPTION</h2>
<p>Debug tool for filesystem driver.</p>
<dl> 
<dt><b>-C</b>, <b>--crypto</b></dt> 
<dd>Mount crypto devices.</dd> 
<dt><b>-d</b>, <b>--debug</b>=<i>STRING</i></dt> 
<dd>Set debug environment variable.</dd> 
<dt><b>-K</b>, <b>--zfs-key</b>=<i>FILE</i>|prompt</dt> 
<dd>Load zfs crypto key.</dd> 
<dt><b>-r</b>, <b>--root</b>=<i>DEVICE_NAME</i></dt> 
<dd>Set root device.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print verbose messages.</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print program version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>grub-mount</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>grub-mount</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info grub-mount</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
