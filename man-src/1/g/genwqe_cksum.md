---
title: "genwqe_cksum(1)"
name: "genwqe_cksum"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genwqe_cksum/"
description: "genwqe_cksum – IBM Hardware Accelerator Tool."
---

<p>genwqe_cksum – IBM Hardware Accelerator Tool.</p> <h2>SYNOPSIS</h2>
<pre><code>genwqe_cksum [-h] [-v, --verbose] [-C, --card &lt;cardno&gt;|RED]</code></pre><h2>DESCRIPTION</h2>
<p><b>-C</b>, <b>--card</b> &lt;cardno&gt; use cardno for operation (default 0)</p>
<p><b>-A</b>, <b>--accel</b> = GENWQE | CAPI. (CAPI only for ppc64le)</p>
<p><b>-V</b>, <b>--version</b> show Software Version</p>
<p><b>-X</b>, <b>--cpu</b> &lt;only run on this CPU number&gt;</p>
<p><b>-D</b>, <b>--debug</b> &lt;create extended debug data on failure&gt;</p>
<p><b>-G</b>, <b>--use-sglist</b> use the scatter gather list support</p>
<p><b>-c</b>, <b>--check-result]</b> check result against the software</p>
<p><b>-s</b>, <b>--bufsize</b> &lt;bufsize/default is 4KiB&gt;</p>
<p><b>-a</b>, <b>--adler32</b> use adler32 instead of crc32</p>
<dl> 
 
<dd>FILE...</dd>
</dl>
<p>This utility sends memcopy/checksum DDCBs to the application chip unit. The CRC32 is compatible to zlib. The UNIX program cksum is using a different variation of the algorithm.</p>
