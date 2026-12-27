---
title: "gelf_update_phdr(3)"
name: "gelf_update_phdr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_update_phdr/"
description: "gelf_update_phdr – copy a class-independent program header table entry into an ELF descriptor"
---

<p>gelf_update_phdr – copy a class-independent program header table entry into an ELF descriptor</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
int gelf_update_phdr (Elf *elf, int ndx, GElf_Phdr *src);</code></pre><h2>DESCRIPTION</h2>
<p><b>gelf_update_phdr</b>() copies the class-independent program header table entry from the structure pointed to by <i>src</i> into the program header table of <i>elf</i> at index <i>ndx .</i> The program header table entry is translated as necessary to match the class (<b>ELFCLASS32</b> or <b>ELFCLASS64</b>) of the underlying object file.</p>
<p>If <i>elf</i> has class <b>ELFCLASS32</b> then <b>p_offset</b>, <b>p_vaddr</b>, <b>p_paddr</b>, <b>p_filesz</b>, <b>p_memsz</b>, and <b>p_align</b> must fit within unsigned 32-bit values.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>Pointer to an ELF descriptor of kind <b>ELF_K_ELF</b>.  </dd> 
<dt><i>ndx</i></dt> 
<dd>Index of the program header table entry to be updated. The number of program header table entries associated with <i>elf</i> can be obtained with <b>elf_getphdrnum</b>().  </dd> 
<dt><i>src</i></dt> 
<dd>Pointer to a <b>GElf_Phdr</b> structure that holds the caller's desired program header table entry contents. <i>src</i> must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, this function returns a non-zero value and updates the program header table entry at index <i>ndx</i>. The program header table will be flagged with <b>ELF_F_DIRTY</b>. On failure, it returns 0 and sets elf_errno. If <i>elf</i> is NULL then 0 is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_flagphdr</b>(3), <b>elf_getphdrnum</b>(3), <b>gelf_getphdr</b>(3), <b>gelf_newphdr</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_update_phdr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
