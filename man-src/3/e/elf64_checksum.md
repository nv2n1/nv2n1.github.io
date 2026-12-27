---
title: "elf64_checksum(3)"
name: "elf64_checksum"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf64_checksum/"
description: "elf32_checksum, elf64_checksum – compute the checksum for a 32-bit or 64-bit ELF object file"
---

<p>elf32_checksum, elf64_checksum – compute the checksum for a 32-bit or 64-bit ELF object file</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
long int elf32_checksum(Elf *elf);
long int elf64_checksum(Elf *elf);</code></pre><h2>DESCRIPTION</h2>
<p>Compute a checksum for the ELF object file referred to by <i>elf</i>. The checksum is computed from permanent parts of the ELF file and the result is repeatable. To be repeatable, strippable sections are not included in computing the checksum. <b>SHT_NOBITS</b> sections are also not included when computing the checksum. The checksum can be used as a value for <b>DT_CHECKSUM</b>.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>The ELF object file for which the checksum is to be computed.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, return the computed checksum. If an error occurs, return -1 and set a libelf error code. The checksum is always calculated as a 4-byte value. If <i>long int</i> is larger than 4 bytes, then the checksum will be extended by padding with zeros.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_errno</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf32_checksum (), elf64_checksum ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
