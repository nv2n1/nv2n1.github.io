---
title: "elf32_newphdr(3)"
name: "elf32_newphdr"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf32_newphdr/"
description: "elf32_newphdr, elf64_newphdr – create a new program header table for a 32-bit or 64-bit ELF object file"
---

<p>elf32_newphdr, elf64_newphdr – create a new program header table for a 32-bit or 64-bit ELF object file</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf32_Phdr *elf32_newphdr(Elf *elf, size_t count);
Elf64_Phdr *elf64_newphdr(Elf *elf, size_t count);</code></pre><h2>DESCRIPTION</h2>
<p>Create a new program header table for the ELF object file referred to by <i>elf</i>. The number of entries in the new program header table is specified by <i>count</i>. A <i>count</i> of zero removes the existing program header table.</p>
<p>The function allocates a new array of <b>Elf32_Phdr</b> and makes it the program header table for <i>elf</i>. The new program header contents are set to zero and any previous program header table is discarded. An ELF header must exist before creating a program header table.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>Pointer to the ELF object for which a new program header table is to be created.  </dd> 
<dt><i>count</i></dt> 
<dd>The number of entries in the new program header table. A count of zero removes the existing program header table.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, return a pointer to the first <b>Elf32_Phdr</b> in the newly created program header table. If <i>elf</i> is NULL then return NULL. If an error occurs, return NULL and set a libelf error code.</p>
 <h2>SEE ALSO</h2>
<p><b>elf32_newehdr</b>(3), <b>elf_errno</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf32_newphdr (), elf64_newphdr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
