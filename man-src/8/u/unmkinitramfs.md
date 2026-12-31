---
title: "unmkinitramfs(8)"
name: "unmkinitramfs"
section: "8"
letter: "u"
url: "/docs/linux/man/8-unmkinitramfs/"
description: "unmkinitramfs – extract content from an initramfs image"
---

<p>unmkinitramfs – extract content from an initramfs image</p>
 <h2>SYNOPSIS</h2>
<pre><code>unmkinitramfs [-v] initramfs-file directory
unmkinitramfs -h</code></pre><h2>DESCRIPTION</h2>
<p>The <b>unmkinitramfs</b> command extracts the content of a given initramfs image using <b>cpio</b> and the appropriate decompressor command.</p>
<p>The initramfs image may be a single compressed cpio archive, or the concatenation of any number of uncompressed cpio archives optionally followed by a compressed cpio archive.</p>
<p>Earlier versions of this command would in some cases unpack an initramfs consisting of multiple archives into multiple subdirectories of the given directory.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display usage information and exit.  </dd> 
<dt><b>-v</b></dt> 
<dd>Display verbose messages about extraction.   </dd>
</dl> <h2>USAGE EXAMPLES</h2>
<p>Extract initramfs content of current running kernel:</p>

<p><b>unmkinitramfs /boot/initrd.img-$(uname -r) initramfs/</b></p>

 <h2>BUGS</h2>
<p><b>unmkinitramfs</b> does not support initramfs images with more than one compressed cpio archive.</p>
 <h2>AUTHOR</h2>
<p>The initramfs-tools are written by Maximilian Attems &lt;maks@debian.org&gt; and numerous others.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/7-initramfs-tools/">initramfs-tools</a></i>(7), <i><a href="/docs/linux/man/8-lsinitramfs/">lsinitramfs</a></i>(8), <i><a href="/docs/linux/man/8-mkinitramfs/">mkinitramfs</a></i>(8), <i><a href="/docs/linux/man/8-update-initramfs/">update-initramfs</a></i>(8).</p>
