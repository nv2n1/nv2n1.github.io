---
title: "gelf_getphdr(3)"
name: "gelf_getphdr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_getphdr/"
description: "gelf_getphdr – Retrieve class-independent program header table entries for an ELF object file"
---

<p>gelf_getphdr – Retrieve class-independent program header table entries for an ELF object file</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
GElf_Phdr *gelf_getphdr (Elf *elf, int ndx, GElf_Phdr *dst);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve the class-independent program header table entry at index <i>ndx</i> for ELF descriptor <i>elf</i> and store it in <i>dst</i>. See <b>elf_getphdrnum</b>(3) for information on how to acquire the number of entries in the program header table.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>ELF descriptor of kind <b>ELF_K_ELF</b> from which to retrieve the program header table entry.  </dd> 
<dt><i>ndx</i></dt> 
<dd>The index of the program header table entry to be retrieved.  </dd> 
<dt><i>dst</i></dt> 
<dd>Pointer to a caller-provided <b>GElf_Phdr</b> that will receive the requested program header table entry.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, the requested entry is copied into <i>dst</i> and <i>dst is returned.</i> On failure, NULL is returned and elf_errno is set. If <i>elf</i> is NULL, then NULL is returned and elf_errno is not set.</p>
 <h2>SEE ALSO</h2>
<p><b>elf32_getphdr</b>(3), <b>elf64_getphdr</b>(3), <b>elf_getphdrnum</b>(3), <b>gelf_newphdr</b>(3), <b>gelf_update_phdr</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_getphdr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
