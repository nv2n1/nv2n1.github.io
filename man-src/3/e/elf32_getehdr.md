---
title: "elf32_getehdr(3)"
name: "elf32_getehdr"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf32_getehdr/"
description: "elf32_getehdr – retrieve the ELF header for a 32-bit ELF descriptor"
---

<p>elf32_getehdr – retrieve the ELF header for a 32-bit ELF descriptor</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf32_Ehdr *elf32_getehdr(Elf *elf);</code></pre><h2>DESCRIPTION</h2>
<p><b>elf32_getehdr</b> retrieves the ELF header for the given 32-bit ELF descriptor <i>elf.</i> The ELF header contains crucial metadata about the ELF file, such as the type, machine, version, entry point, program header table offset, and section header table offset. See <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5) for more information regarding the ELF header.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>Pointer to the ELF descriptor from which to retrieve the ELF header.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>elf32_getehdr</b> returns a pointer to the <b>Elf32_Ehdr</b> structure. If the ELF descriptor is invalid or not a 32-bit ELF, it returns NULL and sets an error code retrievable by <b>elf_errno</b>(3).</p>
 <h2>SEE ALSO</h2>
<p><b>elf64_getehdr</b>(3), <b>elf_begin</b>(3), <b>elf_errno</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
