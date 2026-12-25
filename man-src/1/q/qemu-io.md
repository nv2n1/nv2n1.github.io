---

title: "qemu-io(1)"
name: "qemu-io"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qemu-io/"
description: "qemu-io – QEMU Disk exerciser"
---

<p>qemu-io – QEMU Disk exerciser</p> <h2>SYNOPSIS</h2>
<pre><code>qemu-io [-h] [-V] [-rsnm] [-c cmd] ... [file]</code></pre><h2>DESCRIPTION</h2>
<p>qemu-io is a command line utility to exercise the QEMU I/O path.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --cmd &lt;cmd&gt;</b></dt> 
<dd>Command to execute</dd> 
<dt><b>-r, --read-only</b></dt> 
<dd>Export read-only</dd> 
<dt><b>-s, --snapshot</b></dt> 
<dd>Use snapshot file</dd> 
<dt><b>-n, --nocache</b></dt> 
<dd>Disable host cache</dd> 
<dt><b>-g, --growable</b></dt> 
<dd>Allow file to grow (only applies to protocols)</dd> 
<dt><b>-m, --misalign</b></dt> 
<dd>Misalign allocations for O_DIRECT</dd> 
<dt><b>-k, --native-aio</b></dt> 
<dd>Use kernel AIO implementation (on Linux only)</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display help and exit</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Output version information and exit</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1), <b><a href="/docs/linux/man/8-qemu-nbd/">qemu-nbd</a></b>(8)</p> <h2>AUTHOR</h2>
<p>QEMU project</p>
<p>This manual page was written by Asias He &lt;asias.hejun@gmail.com&gt;, for the Debian project (and may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the Creative Commons Attribution-Share Alike 3.0 United States License. (See http://creativecommons.org/licenses/by-sa/3.0/us/legalcode)</p>
