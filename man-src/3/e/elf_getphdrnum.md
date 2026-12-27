---
title: "elf_getphdrnum(3)"
name: "elf_getphdrnum"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_getphdrnum/"
description: "elf_getphdrnum – retrieve the number of program headers in an ELF file"
---

<p>elf_getphdrnum – retrieve the number of program headers in an ELF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
int elf_getphdrnum("Elf *elf", size_t *dst );</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_getphdrnum</b>() function stores the number of program headers associated with the ELF descriptor <i>elf</i> into the variable pointed to by <i>dst</i>.</p>
<p>If the number of program headers exceeds the representable range of the <i>e_phnum</i> field in the ELF header, the ELF specification allows encoding the true count in section header 0’s <i>sh_info</i> field, and sets <i>e_phnum</i> to the reserved value <b>PN_XNUM</b> (always 0xFFFF). This function transparently handles that case.</p>
<p>The function also ensures the returned count of program headers does not exceed the number that can actually be addressed in the program header table. This is important when indexing into the array returned by <b>elf32_getphdr</b>() or <b>elf64_getphdr</b>().</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>A pointer to an <b>Elf</b> descriptor. The descriptor must represent an ELF binary with <i>Elf_Kind</i> <b>ELF_K_ELF .</b>  </dd> 
<dt><i>dst</i></dt> 
<dd>On success, the number of program headers in <i>elf</i> is written here. Must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success and stores the result in <i>dst</i>. Returns -1 on failure and sets elf_errno. Returns -1 without setting errno if <b>elf</b> is NULL .</p>
 <h2>SEE ALSO</h2>
<p><b>elf32_getphdr</b>(3), <b>elf64_getphdr</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_getphdrnum ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
