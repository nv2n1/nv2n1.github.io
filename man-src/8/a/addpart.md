---
title: "addpart(8)"
name: "addpart"
section: "8"
letter: "a"
url: "/docs/linux/man/8-addpart/"
description: "addpart – tell the kernel about the existence of a partition"
---

<p>addpart – tell the kernel about the existence of a partition</p> <h2>SYNOPSIS</h2>
<pre><code>addpart device partition start length</code></pre><h2>DESCRIPTION</h2>
<p><b>addpart</b> tells the Linux kernel about the existence of the specified partition. The command is a simple wrapper around the &quot;add partition&quot; ioctl.</p>
<p>This command doesn’t manipulate partitions on a block device.</p> <h2>PARAMETERS</h2>
<p><i>device</i></p>
<p>The disk device.</p>
<p><i>partition</i></p>
<p>The partition number.</p>
<p><i>start</i></p>
<p>The beginning of the partition (in 512-byte sectors).</p>
<p><i>length</i></p>
<p>The length of the partition (in 512-byte sectors).</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-delpart/">delpart</a></b>(8), <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8), <b><a href="/docs/linux/man/8-parted/">parted</a></b>(8), <b><a href="/docs/linux/man/8-partprobe/">partprobe</a></b>(8), <b><a href="/docs/linux/man/8-partx/">partx</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>addpart</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
