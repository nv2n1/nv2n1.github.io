---
title: "gelf_offscn(3)"
name: "gelf_offscn"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_offscn/"
description: "gelf_offscn – return descriptor for an ELF section at a given file offset"
---

<p>gelf_offscn – return descriptor for an ELF section at a given file offset</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
Elf_Scn *gelf_offscn(Elf *elf, GElf_Off offset);</code></pre><h2>DESCRIPTION</h2>
<p><b>gelf_offscn</b>() retrieves the section descriptor for the non-empty section with <b>sh_offset</b> equal to <i>offset</i>. This function will not return descriptors for <b>SHT_NOBITS</b> sections since they are empty by definition.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>Pointer to an ELF descriptor with kind <b>ELF_K_ELF</b>.  </dd> 
<dt><i>offset</i></dt> 
<dd>The file offset (in bytes) of the section to be retrieved.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>gelf_offscn</b>() returns a pointer to the <i>Elf_Scn</i> of the non-empty section with a sh_offset matching <i>offset</i>.</p>
<p>On failure, <b>NULL</b> is returned and elf_errno is set to indicate the error. If <i>elf</i> is NULL, then NULL is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>elf32_offscn</b>(3), <b>elf64_offscn</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_offscn ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
<p>HISTORY <b>gelf_offscn</b> first appeared in elfutils 0.112. This elfutils libelf function may not be found in other libelf implementations.</p>
