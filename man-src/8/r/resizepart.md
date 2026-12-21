---
title: "resizepart(8)"
name: "resizepart"
section: "8"
letter: "r"
url: "/docs/linux/man/8-resizepart/"
description: "resizepart – tell the kernel about the new size of a partition"
---

<p>resizepart – tell the kernel about the new size of a partition</p> <h2>SYNOPSIS</h2>
<pre><code>resizepart device partition length</code></pre><h2>DESCRIPTION</h2>
<p><b>resizepart</b> tells the Linux kernel about the new size of the specified partition. The command is a simple wrapper around the &quot;resize partition&quot; ioctl.</p>
<p>This command doesn’t manipulate partitions on a block device.</p> <h2>PARAMETERS</h2>
<p><i>device</i></p>
<p>The disk device.</p>
<p><i>partition</i></p>
<p>The partition number.</p>
<p><i>length</i></p>
<p>The new length of the partition (in 512-byte sectors).</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-addpart/">addpart</a></b>(8), <b><a href="/docs/linux/man/8-delpart/">delpart</a></b>(8), <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8), <b><a href="/docs/linux/man/8-parted/">parted</a></b>(8), <b><a href="/docs/linux/man/8-partprobe/">partprobe</a></b>(8), <b><a href="/docs/linux/man/8-partx/">partx</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>resizepart</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
