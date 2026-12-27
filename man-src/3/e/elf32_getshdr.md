---
title: "elf32_getshdr(3)"
name: "elf32_getshdr"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf32_getshdr/"
description: "elf32_getshdr, elf64_getshdr – retrieve the section header for a section in 32-bit or 64-bit ELF object file"
---

<p>elf32_getshdr, elf64_getshdr – retrieve the section header for a section in 32-bit or 64-bit ELF object file</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf32_Shdr *elf32_getshdr(Elf_Scn *scn);
Elf64_Shdr *elf64_getshdr(Elf_Scn *scn);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve the section header for the section referred to by <i>scn</i>. If the retrieved section header is modified, <b>elf_flagshdr</b> must be called with <b>ELF_C_SET</b> and <b>ELF_F_DIRTY</b> in order to write the modified section header to disk.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>scn</i></dt> 
<dd>The section descriptor whose section header is to be retrieved.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, return a pointer to the section header. If scn is NULL then NULL will be returned. If an error occurs, return NULL and set a libelf error code.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_errno</b>(3), <b>elf_flagshdr</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf32_getshdr (), elf64_getshdr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
