---
title: "elf64_newehdr(3)"
name: "elf64_newehdr"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf64_newehdr/"
description: "elf32_newehdr, elf64_newehdr – create a new ELF header for a 32-bit or 64-bit ELF object file"
---

<p>elf32_newehdr, elf64_newehdr – create a new ELF header for a 32-bit or 64-bit ELF object file</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf32_Ehdr *elf32_newehdr(Elf *elf);
Elf64_Ehdr *elf64_newehdr(Elf *elf);</code></pre><h2>DESCRIPTION</h2>
<p>This function initializes a new ELF header and associates it with <i>elf</i>. If <i>elf</i> already has an ELF header associated with it, no new header will be created and the existing header will be returned. An ELF header must be present before calling <b>elf_newscn</b> or <b>elf_newphdr</b>.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>ELF descriptor for which a new ELF header is to be created.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, return a pointer to the newly created ELF header. If <i>elf</i> already has an ELF header associated with it, this pre-existing header is returned and no new header is created. On failure, return NULL and set a libelf error code.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_errno</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf32_newehdr (), elf64_newehdr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
