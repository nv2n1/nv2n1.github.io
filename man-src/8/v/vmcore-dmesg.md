---
title: "vmcore-dmesg(8)"
name: "vmcore-dmesg"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vmcore-dmesg/"
description: "vmcore-dmesg – extract the dmesg from a vmcore"
---

<p>vmcore-dmesg – extract the dmesg from a vmcore</p> <h2>SYNOPSIS</h2>
<pre><code>vmcore-dmesg vmcore</code></pre><h2>DESCRIPTION</h2>
<p><b>vmcore-dmesg</b> extracts the dmesg from a vmcore and write it to standard out. <b>vmcore-dmesg</b> works against either <b>/proc/vmcore</b> in a crash dump capture context or a copy of <b>/proc/vmcore</b> that has been saved for later analysis. A single build of <b>vmcore-dmesg</b> should work against any linux vmcore written created on any architecture.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-kexec/">kexec</a>(8)</p> <h2>AUTHOR</h2>
<p>vmcore-dmesg was written by Eric Biederman.</p>
