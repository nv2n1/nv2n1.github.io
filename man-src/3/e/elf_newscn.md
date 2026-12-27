---
title: "elf_newscn(3)"
name: "elf_newscn"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_newscn/"
description: "elf_newscn – create a new section for an ELF descriptor"
---

<p>elf_newscn – create a new section for an ELF descriptor</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf_Scn *elf_newscn(Elf * elf");"</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_newscn</b>() function creates a new section descriptor for the ELF descriptor <i>elf.</i></p>
<p>Each call to <b>elf_newscn</b>() appends a new section to the internal list of sections for the ELF descriptor. It also creates a corresponding empty section header, which is zero-initialized and marked dirty. If <i>elf</i> does not have any sections yet then <b>elf_newscn</b> will also create the null section with <i>sh_type</i> <b>SHT_NULL</b> at section index 0.</p>
<p>A newly created section has no name or type and must be properly initialized before calling <b>elf_update</b>(). Use <b>elf32_getshdr</b>() or <b>elf64_getshdr</b>() to obtain the section header structure, then populate the required fields. Use <b>elf_newdata</b>() to associate one or more data buffers with the new section.</p>
<p>The section with index 0 (the null section) is reserved and cannot have data added to it. <b>elf_newscn</b>() will never return this section.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>An ELF descriptor that must at least have an <i>Elf32_Ehdr</i> or <i>Elf64_Ehdr</i> associated with it.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>elf_newscn</b>() returns a pointer to a new section descriptor. On failure, it returns NULL and sets elf_errno. If <i>elf</i> is NULL, then NULL is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>elf32_getshdr</b>(3), <b>elf64_getshdr</b>(3), <b>elf_getdata</b>(3), <b>elf_newdata</b>(3), <b>elf_update</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_newscn ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
