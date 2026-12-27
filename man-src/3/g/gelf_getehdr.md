---
title: "gelf_getehdr(3)"
name: "gelf_getehdr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_getehdr/"
description: "gelf_getehdr – retrieve the header of an ELF binary as a class-independent structure"
---

<p>gelf_getehdr – retrieve the header of an ELF binary as a class-independent structure</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
GElf_Ehdr *gelf_getehdr(Elf *elf, GElf_Ehdr *dest );</code></pre><h2>DESCRIPTION</h2>
<p><b>gelf_getehdr()</b> retrieve the ELF header of the binary referenced by <i>elf</i> as a class-independent <b>GElf_Ehdr</b> representation.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>Pointer to an ELF descriptor.</dd> 
<dt><i>dest</i></dt> 
<dd>Pointer to a caller-provided <b>GElf_Ehdr</b> structure that will receive the translated file header. Must not be NULL. On success, the function stores the header in <i>*dest</i>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, returns <i>dest</i>. On failure, returns <b>NULL</b> and sets elf_errno. If <i>elf</i> is NULL, NULL is returned and elf_errno is not set.</p>
 <h2>SEE ALSO</h2>
<p><b>gelf_newehdr</b>(3), <b>gelf_update_ehdr</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_getehdr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
