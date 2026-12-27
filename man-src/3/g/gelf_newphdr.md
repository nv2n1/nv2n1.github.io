---
title: "gelf_newphdr(3)"
name: "gelf_newphdr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_newphdr/"
description: "gelf_newphdr – allocate and initialize a new program header table"
---

<p>gelf_newphdr – allocate and initialize a new program header table</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
void *gelf_newphdr(Elf *elf, size_t phnum);</code></pre><h2>DESCRIPTION</h2>
<p><b>gelf_newphdr</b>() creates a new program header table with <i>phnum</i> entries for the ELF descriptor <i>elf</i>, zeroing all entries. If a program header table already exists for <i>elf</i>, it is discarded. If <i>phnum</i> is zero, any existing program header table is removed.</p>

<p>This array is maintained within the ELF descriptor and must not be freed directly. After calling <b>gelf_newphdr</b>(), any previously obtained program header pointers for the same descriptor become invalid. An ELF header must exist before creating a program header table.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>Pointer to an ELF descriptor of kind <b>ELF_K_ELF</b>.  </dd> 
<dt><i>phnum</i></dt> 
<dd>Number of entries in the new program header table. If zero, any existing program header table is removed.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, returns a non-NULL void pointer to the new program header table. The new program header table can be retrieved as a <b>GElf_Phdr *</b> using <b>gelf_getphdr</b>(). <b>elf32_getphdr</b>() or <b>elf64_getphdr</b>() can also be used depending on the class of <i>elf</i>. If <i>phnum</i> is 0, then any existing program header table is removed and NULL is returned. On failure, NULL is returned and elf_errno is set. If <i>elf</i> is NULL, then NULL is returned without setting elf_errno.</p>
<p>Other libelf implementations of <b>gelf_newphdr</b>() may use a different return type.</p>
 <h2>SEE ALSO</h2>
<p><b>gelf_getphdr</b>(3), <b>gelf_update_phdr</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_newphdr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
