---
title: "elf64_getehdr(3)"
name: "elf64_getehdr"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf64_getehdr/"
description: "elf64_getehdr – retrieve the ELF header for a 64-bit ELF descriptor"
---

<p>elf64_getehdr – retrieve the ELF header for a 64-bit ELF descriptor</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf64_Ehdr *elf64_getehdr(Elf *elf);</code></pre><h2>DESCRIPTION</h2>
<p><b>elf64_getehdr</b> retrieves the ELF header for the given 64-bit ELF descriptor <i>elf.</i> The ELF header contains crucial metadata about the ELF file, such as the type, machine, version, entry point, program header table offset, and section header table offset. See <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5) for more information regarding the ELF header.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>Pointer to the ELF descriptor from which to retrieve the ELF header.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>elf64_getehdr</b> returns a pointer to the <b>Elf64_Ehdr</b> structure. If the ELF descriptor is invalid or not a 64-bit ELF, it returns NULL and sets an error code retrievable by <b>elf_errno</b>(3).</p>
 <h2>SEE ALSO</h2>
<p><b>elf32_getehdr</b>(3), <b>elf_begin</b>(3), <b>elf_errno</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
