---
title: "gelf_update_ehdr(3)"
name: "gelf_update_ehdr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_update_ehdr/"
description: "gelf_update_ehdr – copy a class-independent ELF header into an ELF descriptor"
---

<p>gelf_update_ehdr – copy a class-independent ELF header into an ELF descriptor</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
int gelf_update_ehdr(Elf *elf, GElf_Ehdr *src);</code></pre><h2>DESCRIPTION</h2>
<p><b>gelf_update_ehdr</b>() copies the class-independent ELF header from the structure pointed to by <i>src</i> into the ELF descriptor <i>elf .</i> The header is translated as necessary to match the class ( <b>ELFCLASS32</b> or <b>ELFCLASS64</b>) of the underlying object.</p>
<p>If <i>elf</i> has class <b>ELFCLASS32</b> then <b>e_entry</b>, <b>e_phoff</b> and <b>e_shoff</b> must be expressible as 32-bit values. This function also marks the Ehdr dirty (see <b>elf_flagehdr</b>()).</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>Pointer to an ELF descriptor of kind <b>ELF_K_ELF</b>.  </dd> 
<dt><i>src</i></dt> 
<dd>Pointer to a <b>GElf_Ehdr</b> structure that holds the caller’s desired header contents. Must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>gelf_update_ehdr</b>() returns a non-zero value. On failure, it returns 0 and sets elf_errno. If <i>elf</i> is NULL, then 0 is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>gelf_getehdr</b>(3), <b>gelf_newehdr</b>(3), <b>elf_flagehdr</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_update_ehdr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
