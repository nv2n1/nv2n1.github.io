---
title: "blockdev(8)"
name: "blockdev"
section: "8"
letter: "b"
url: "/docs/linux/man/8-blockdev/"
description: "blockdev – call block device ioctls from the command line"
---

<p>blockdev – call block device ioctls from the command line</p> <h2>SYNOPSIS</h2>
<p>blockdev [-q] [-v] command [command...] device [device...]</p><p>blockdev --report [device...]</p><p>blockdev -h|-V</p><h2>DESCRIPTION</h2>
<p>The utility <b>blockdev</b> allows one to call block device ioctls from the command line.</p> <h2>OPTIONS</h2>
<p><b>-q</b></p>
<p>Be quiet.</p>
<p><b>-v</b></p>
<p>Be verbose.</p>
<p><b>--report</b></p>
<p>Print a report for the specified device. It is possible to give multiple devices. If none is given, all devices which appear in <i>/proc/partitions</i> are shown. Note that the partition StartSec is in 512-byte sectors.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>COMMANDS</h2>
<p>It is possible to give multiple devices and multiple commands.</p>
<p><b>--flushbufs</b></p>
<p>Flush buffers.</p>
<p><b>--getalignoff</b></p>
<p>Get alignment offset.</p>
<p><b>--getbsz</b></p>
<p>Print the blocksize in bytes. This size does not describe device topology. It’s the size used internally by the kernel and it may be modified (for example) by filesystem driver on mount.</p>
<p><b>--getdiscardzeroes</b></p>
<p>Get discard zeroes support status.</p>
<p><b>--getdiskseq</b></p>
<p>Get disk sequence number.</p>
<p><b>--getzonesz</b></p>
<p>Get zone size in 512-byte sectors.</p>
<p><b>--getfra</b></p>
<p>Get filesystem readahead in 512-byte sectors.</p>
<p><b>--getiomin</b></p>
<p>Get minimum I/O size.</p>
<p><b>--getioopt</b></p>
<p>Get optimal I/O size.</p>
<p><b>--getmaxsect</b></p>
<p>Get max sectors per request.</p>
<p><b>--getpbsz</b></p>
<p>Get physical block (sector) size.</p>
<p><b>--getra</b></p>
<p>Print readahead (in 512-byte sectors).</p>
<p><b>--getro</b></p>
<p>Get read-only. Print 1 if the device is read-only, 0 otherwise.</p>
<p><b>--getsize64</b></p>
<p>Print device size in bytes.</p>
<p><b>--getsize</b></p>
<p>Print device size (32-bit!) in sectors. Deprecated in favor of the <b>--getsz</b> option.</p>
<p><b>--getss</b></p>
<p>Print logical sector size in bytes - usually 512.</p>
<p><b>--getsz</b></p>
<p>Get size in 512-byte sectors.</p>
<p><b>--rereadpt</b></p>
<p>Reread partition table.</p>
<p><b>--setbsz</b> <i>bytes</i></p>
<p>Set blocksize. Note that the block size is specific to the current file descriptor opening the block device, so the change of block size only persists for as long as <b>blockdev</b> has the device open, and is lost once <b>blockdev</b> exits.</p>
<p><b>--setfra</b> <i>sectors</i></p>
<p>Set filesystem readahead (same as <b>--setra</b> on 2.6 kernels).</p>
<p><b>--setra</b> <i>sectors</i></p>
<p>Set readahead (in 512-byte sectors).</p>
<p><b>--setro</b></p>
<p>Set read-only. The currently active access to the device may not be affected by the change. For example, a filesystem already mounted in read-write mode will not be affected. The change applies after remount.</p>
<p><b>--setrw</b></p>
<p>Set read-write.</p> <h2>AUTHORS</h2>
<p><b>blockdev</b> was written by Andries E. Brouwer and rewritten by Karel Zak.</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>blockdev</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
