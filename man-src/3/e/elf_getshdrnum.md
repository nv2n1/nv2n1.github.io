---
title: "elf_getshdrnum(3)"
name: "elf_getshdrnum"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_getshdrnum/"
description: "elf_getshdrnum, elf_getshnum – retrieve the number of section headers in an ELF file"
---

<p>elf_getshdrnum, elf_getshnum – retrieve the number of section headers in an ELF file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
int elf_getshdrnum("Elf *elf", size_t *dst );
int elf_getshnum("Elf *elf", size_t *dst ); (deprecated)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_getshdrnum</b>() function stores the number of section headers (sections) associated with the ELF descriptor <i>elf</i> into the variable pointed to by <i>dst</i>.</p>
<p>It transparently handles both standard and extended section header counts. If the number of section headers exceeds the representable range of the <i>e_shnum</i> field in the ELF header, the ELF specification allows encoding the true count in section header 0’s <i>sh_size</i> field, and sets <i>e_shnum</i> to 0. This function transparently handles that case.</p>
<p>The function <b>elf_getshnum</b>() is a deprecated alias for <b>elf_getshdrnum</b>() and should not be used in new code (see HISTORY).</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>A pointer to an <b>Elf</b> descriptor opened with <b>elf_begin</b>(3). The descriptor must represent a file of kind <b>ELF_K_ELF .</b> If NULL, the function returns -1 without setting elf_errno.  </dd> 
<dt><i>dst</i></dt> 
<dd>Pointer to a <b>size_t</b> variable. On success, the number of section headers is written here. Must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success and stores the result in <i>dst</i>. Returns -1 on failure.</p>
 <h2>SEE ALSO</h2>
<p><b>elf32_getshdr</b>(3), <b>elf64_getshdr</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_getshdrnum (), elf_getshnum()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
 <h2>HISTORY</h2>
<p><b>elf_getshdrnum</b> first appeared in elfutils 0.142. This function was added due to elf_getshnum return value inconsistencies between different libelf implementations. <b>elf_getshdrnum</b> was introduced to ensure that 0 is returned on success across all libelf implementations.</p>
