---
title: "gelf_getshdr(3)"
name: "gelf_getshdr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_getshdr/"
description: "gelf_getshdr – retrieve a section header into a class-independent structure"
---

<p>gelf_getshdr – retrieve a section header into a class-independent structure</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
GElf_Shdr *gelf_getshdr(Elf_Scn *scn, GElf_Shdr *dst);</code></pre><h2>DESCRIPTION</h2>
<p><b>gelf_getshdr</b>() retrieves the section header associated with the section descriptor <i>scn</i>, translating it into the class-independent <b>GElf_Shdr</b> representation. The header is copied into the structure referenced by <i>dst</i>.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>scn</i></dt> 
<dd>Pointer to a section descriptor of type <b>Elf_Scn</b>.  </dd> 
<dt><i>dst</i></dt> 
<dd>Pointer to a caller-provided <b>GElf_Shdr</b> structure to receive the section header.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>gelf_getshdr()</b> stores the section header in <i>dst</i> and returns <i>dst</i>. On failure, NULL is returned and elf_errno is set. If <i>scn</i> is NULL then NULL is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>elf32_getshdr</b>(3), <b>elf64_getshdr</b>(3), <b>gelf_update_shdr</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_getshdr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
