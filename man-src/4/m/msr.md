---
title: "msr(4)"
name: "msr"
section: "4"
letter: "m"
url: "/docs/linux/man/4-msr/"
description: "msr – x86 CPU MSR access device"
---

<p>msr – x86 CPU MSR access device</p> <h2>DESCRIPTION</h2>
<p><i>/dev/cpu/CPUNUM/msr</i> provides an interface to read and write the model-specific registers (MSRs) of an x86 CPU. <i>CPUNUM</i> is the number of the CPU to access as listed in <i>/proc/cpuinfo</i>.</p>
<p>The register access is done by opening the file and seeking to the MSR number as offset in the file, and then reading or writing in chunks of 8 bytes. An I/O transfer of more than 8 bytes means multiple reads or writes of the same register.</p>
<p>This file is protected so that it can be read and written only by the user <i>root</i>, or members of the group <i>root</i>.</p> <h2>NOTES</h2>
<p>The <i>msr</i> driver is not auto-loaded. On modular kernels you might need to use the following command to load it explicitly before use:</p>

<pre>$ modprobe msr
</pre><h2>SEE ALSO</h2>
<p>Intel Corporation Intel 64 and IA-32 Architectures Software Developer's Manual Volume 3B Appendix B, for an overview of the Intel CPU MSRs.</p>
