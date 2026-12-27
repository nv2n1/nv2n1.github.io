---
title: "elf32_getphdr(3)"
name: "elf32_getphdr"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf32_getphdr/"
description: "elf32_getphdr, elf64_getphdr – retrieve the program header table for a 32-bit or 64-bit ELF object file"
---

<p>elf32_getphdr, elf64_getphdr – retrieve the program header table for a 32-bit or 64-bit ELF object file</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf32_Phdr *elf32_getphdr(Elf *elf);
Elf64_Phdr *elf64_getphdr(Elf *elf);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve the program header table for the given ELF descriptor <i>elf</i>. The number of elements in the program header table can be retrieved with <b>elf32_getphdrnum</b> and <b>elf64_getphdrnum</b>. <b>elf32_newphdr</b> and <b>elf64_newphdr</b> change the size of the program header table or to delete it. If changing an element of the program header table, you must call elf_flagphdr with <b>ELF_C_SET</b> and <b>ELF_F_DIRTY</b> in order to write the new data to disk.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>ELF descriptor from which to retrieve the program header table.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, return a pointer to the program header table. Return NULL if there is no program header. On failure, return NULL and set a libelf error code.</p>
 <h2>SEE ALSO</h2>
<p><b>elf32_newphdr</b>(3), <b>elf_errno</b>(3), <b>elf_getphdrnum</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf32_getphdr (), elf64_getphdr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
