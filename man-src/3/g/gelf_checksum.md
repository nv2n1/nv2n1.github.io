---
title: "gelf_checksum(3)"
name: "gelf_checksum"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_checksum/"
description: "gelf_checksum – compute the checksum for an ELF object file"
---

<p>gelf_checksum – compute the checksum for an ELF object file</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
long int gelf_checksum (Elf *elf);</code></pre><h2>DESCRIPTION</h2>
<p>Compute a checksum for the ELF object file referred to by <i>elf</i>. This function acts as a wrapper around <b>elf32_checksum</b>() and <b>elf64_checksum</b>(). The binary class of <i>elf</i> is used to automatically select between <b>elf32_checksum</b>() and <b>elf64_checksum</b>().</p>
<p>The checksum is computed from permanent parts of the ELF file and the result is repeatable. To be repeatable, strippable sections are not included in computing the checksum. <b>SHT_NOBITS</b> sections are also not included when computing the checksum. The checksum can be used as a value for <b>DT_CHECKSUM</b>.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>The ELF object file for which the checksum is to be computed.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, return the computed checksum. On failure, return -1 and set elf_errno. If <i>elf</i> is NULL then -1 is returned without setting elf_errno.</p>
<p>The checksum is always calculated as a 4-byte value. If <i>long int</i> is larger than 4 bytes, then the checksum will be extended by padding with zeros.</p>
 <h2>SEE ALSO</h2>
<p><b>elf32_checksum</b>(3), <b>elf64_checksum</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_checksum ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
