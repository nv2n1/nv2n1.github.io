---
title: "elf_memory(3)"
name: "elf_memory"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_memory/"
description: "elf_memory – create an ELF descriptor from a memory buffer"
---

<p>elf_memory – create an ELF descriptor from a memory buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf * elf_memory(char *" image , size_t size );</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_memory</b>() function creates a new ELF descriptor from a memory region containing an ELF object. This function is used when the ELF data is already present in memory rather than being read from a file descriptor.</p>
<p>The memory pointed to by <i>image</i> must contain a complete ELF file or archive. The contents must remain valid and unmodified for the lifetime of the resulting ELF descriptor.</p>
<p>The ELF descriptor returned by <b>elf_memory</b>() is opened in read-only mode using ELF_C_READ_MMAP_PRIVATE (see <b>elf_begin</b>). The underlying memory image should not be directly modified by the application while its ELF descriptor is open. Some libelf functions, such as <b>elf_compress</b>() and <b>gelf_update_*</b>(), may internally modify the underlying image and therefore require that the underlying image be writable. The use of a read-only image (e.g., memory mapped with <b>PROT_READ</b> only) may result in failures or crashes.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>image</i></dt> 
<dd>A pointer to a memory buffer that contains the complete contents of an ELF file or archive. If NULL, this function fails and returns NULL.  </dd> 
<dt><i>size</i></dt> 
<dd>The size in bytes of the memory region pointed to by <i>image</i>. Must be at least as much as a full ELF header and should cover the entire ELF object.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>elf_memory</b>() returns a pointer to an <b>Elf</b> descriptor representing the archive or ELF file contained in <i>image</i>.</p>
<p>On failure, it returns NULL and sets an error code retrievable by <b>elf_errmsg</b>(3).</p>

 <h2>SEE ALSO</h2>
<p><b>elf_begin</b>(3), <b>elf_errmsg</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface Attribute Value</b></td> </tr> <tr> <td>elf_memory () Thread safety MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
