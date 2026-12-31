---
title: "lsinitramfs(8)"
name: "lsinitramfs"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lsinitramfs/"
description: "lsinitramfs – list content of an initramfs image"
---

<p>lsinitramfs – list content of an initramfs image</p>
 <h2>SYNOPSIS</h2>
<pre><code>lsinitramfs [-l] initramfs-file...
lsinitramfs -h</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lsinitramfs</b> command lists the content of given initramfs images. It allows one to quickly check the content of one (or multiple) specified initramfs files.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display usage information and exit.  </dd> 
<dt><b>-l</b></dt> 
<dd>Display long and more verbose listing of initramfs content.  </dd>
</dl> <h2>USAGE EXAMPLES</h2>
<p>List initramfs content of current running kernel:</p>

<p><b>lsinitramfs /boot/initrd.img-$(uname -r)</b></p>
<p>List content of two initramfs files in verbose mode:</p>

<p><b>lsinitramfs -l /boot/vmlinuz-2.6.31-grml64 /boot/vmlinuz-2.6.33-grml64</b></p>
 <h2>BUGS</h2>
<p><b>lsinitramfs</b> cannot deal with multiple-segmented initramfs images, except where an early (uncompressed) initramfs with system firmware is prepended to the regular compressed initramfs.</p>
 <h2>AUTHOR</h2>
<p>The initramfs-tools are written by Maximilian Attems &lt;maks@debian.org&gt; and numerous others.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/7-initramfs-tools/">initramfs-tools</a></i>(7), <i><a href="/docs/linux/man/8-mkinitramfs/">mkinitramfs</a></i>(8), <i><a href="/docs/linux/man/8-unmkinitramfs/">unmkinitramfs</a></i>(8), <i><a href="/docs/linux/man/8-update-initramfs/">update-initramfs</a></i>(8).</p>
