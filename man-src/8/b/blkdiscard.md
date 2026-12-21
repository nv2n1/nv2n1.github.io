---
title: "blkdiscard(8)"
name: "blkdiscard"
section: "8"
letter: "b"
url: "/docs/linux/man/8-blkdiscard/"
description: "blkdiscard – discard sectors on a device"
---

<p>blkdiscard – discard sectors on a device</p> <h2>SYNOPSIS</h2>
<pre><code>blkdiscard [options] [-o offset] [-l
    length] device</code></pre><h2>DESCRIPTION</h2>
<p><b>blkdiscard</b> is used to discard device sectors. This is useful for solid-state drives (SSDs) and thinly-provisioned storage. Unlike <b><a href="/docs/linux/man/8-fstrim/">fstrim</a></b>(8), this command is used directly on the block device.</p>
<p>By default, <b>blkdiscard</b> will discard all blocks on the device. Options may be used to modify this behavior based on range or size, as explained below.</p>
<p>The <i>device</i> argument is the pathname of the block device.</p>
<p><b>WARNING: All data in the discarded region on the device will be lost!</b></p>
<p>Since util-linux v2.41, <b>fdisk</b> has the ability to discard sectors on both partitions and unpartitioned areas using the 'T' command. Additionally, <b>sfdisk</b> has the option --discard-free to discard unpartitioned areas.</p> <h2>OPTIONS</h2>
<p>The <i>offset</i> and <i>length</i> arguments may be followed by the multiplicative suffixes KiB (=1024), MiB (=1024*1024), and so on for GiB, TiB, PiB, EiB, ZiB and YiB (the &quot;iB&quot; is optional, e.g., &quot;K&quot; has the same meaning as &quot;KiB&quot;) or the suffixes KB (=1000), MB (=1000*1000), and so on for GB, TB, PB, EB, ZB and YB.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Disable all checking. Since v2.36 the block device is open in exclusive mode (<b>O_EXCL</b>) by default to avoid collision with mounted filesystem or another kernel subsystem. The <b>--force</b> option disables the exclusive access mode.</p>
<p><b>-o</b>, <b>--offset</b> <i>offset</i></p>
<p>Byte offset into the device from which to start discarding. The provided value must be aligned to the device sector size. The default value is zero.</p>
<p><b>-l</b>, <b>--length</b> <i>length</i></p>
<p>The number of bytes to discard (counting from the starting point). The provided value must be aligned to the device sector size. If the specified value extends past the end of the device, <b>blkdiscard</b> will stop at the device size boundary. The default value extends to the end of the device.</p>
<p><b>-p</b>, <b>--step</b> <i>length</i></p>
<p>The number of bytes to discard within one iteration. The default is to discard all by one ioctl call.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Suppress warning messages.</p>
<p><b>-s</b>, <b>--secure</b></p>
<p>Perform a secure discard. A secure discard is the same as a regular discard except that all copies of the discarded blocks that were possibly created by garbage collection must also be erased. This requires support from the device.</p>
<p><b>-z</b>, <b>--zeroout</b></p>
<p>Zero-fill rather than discard.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Display the aligned values of <i>offset</i> and <i>length</i>. If the <b>--step</b> option is specified, it prints the discard progress every second.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p><b>blkdiscard</b> has the following exit status values:</p>
<p><b>0</b></p>
<p>success</p>
<p><b>1</b></p>
<p>failure; incorrect invocation, permissions or any other generic error</p>
<p><b>2</b></p>
<p>failure; since v2.39, the device does not support discard operation</p> <h2>AUTHORS</h2>
<p><i>Lukas Czerner</i> &lt;lczerner@redhat.com&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-fstrim/">fstrim</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>blkdiscard</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
