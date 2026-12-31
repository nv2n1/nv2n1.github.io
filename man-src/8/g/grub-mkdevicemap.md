---
title: "grub-mkdevicemap(8)"
name: "grub-mkdevicemap"
section: "8"
letter: "g"
url: "/docs/linux/man/8-grub-mkdevicemap/"
description: "grub-mkdevicemap – make a device map file automatically"
---

<p>grub-mkdevicemap – make a device map file automatically</p> <h2>SYNOPSIS</h2>
<pre><code>grub-mkdevicemap [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Generate a device map file automatically.</p>
<dl> 
<dt><b>-n</b>, <b>--no-floppy</b></dt> 
<dd>do not probe any floppy drive</dd>
</dl>
<p><b>-s</b>, <b>--probe-second-floppy</b> probe the second floppy drive</p>
<dl> 
<dt><b>-m</b>, <b>--device-map</b>=<i>FILE</i></dt> 
<dd>use FILE as the device map [default=/boot/grub/device.map]</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this message and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version information and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print verbose messages</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-grub@gnu.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-grub-probe/">grub-probe</a></b>(8)</p>
<p>The full documentation for <b>grub-mkdevicemap</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>grub-mkdevicemap</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info grub-mkdevicemap</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
