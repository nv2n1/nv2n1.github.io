---
title: "gelf_update_shdr(3)"
name: "gelf_update_shdr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_update_shdr/"
description: "gelf_update_shdr – copy a class-independent section header into a section descriptor"
---

<p>gelf_update_shdr – copy a class-independent section header into a section descriptor</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
int gelf_update_shdr(Elf_Scn *scn, GElf_Shdr *src);</code></pre><h2>DESCRIPTION</h2>
<p><b>gelf_update_shdr</b>() copies the class-independent section header referenced by <i>src</i> into the section descriptor <i>scn</i>. The section header is translated as necessary to match the class ( <b>ELFCLASS32</b> or <b>ELFCLASS64</b>) of the underlying ELF object. If the underlying ELF object has class <b>ELFCLASS32</b> then the struct members of <i>src</i> must fit into 32-bit field values.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>scn</i></dt> 
<dd>Pointer to a section descriptor of type <b>Elf_Scn</b>.  </dd> 
<dt><i>src</i></dt> 
<dd>Pointer to a <b>GElf_Shdr</b> structure containing the caller’s desired section header contents.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>gelf_update_shdr</b>() returns a non-zero value and marks <i>scn</i> with the <b>ELF_F_DIRTY</b> flag. On failure, this function returns 0 and elf_errno is set. If <i>scn</i> or <i>src</i> are NULL, then 0 is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>gelf_getshdr</b>(3), <b>elf_getscn</b>(3), <b>elf_nextscn</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_update_shdr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
