---
title: "delpart(8)"
name: "delpart"
section: "8"
letter: "d"
url: "/docs/linux/man/8-delpart/"
description: "delpart – tell the kernel to forget about a partition"
---

<p>delpart – tell the kernel to forget about a partition</p> <h2>SYNOPSIS</h2>
<pre><code>delpart device partition</code></pre><h2>DESCRIPTION</h2>
<p><b>delpart</b> asks the Linux kernel to forget about the specified <i>partition</i> (a number) on the specified <i>device</i>. The command is a simple wrapper around the &quot;del partition&quot; ioctl.</p>
<p>This command doesn’t manipulate partitions on a block device.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-addpart/">addpart</a></b>(8), <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8), <b><a href="/docs/linux/man/8-parted/">parted</a></b>(8), <b><a href="/docs/linux/man/8-partprobe/">partprobe</a></b>(8), <b><a href="/docs/linux/man/8-partx/">partx</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>delpart</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
