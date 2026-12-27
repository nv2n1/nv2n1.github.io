---
title: "gelf_newehdr(3)"
name: "gelf_newehdr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_newehdr/"
description: "gelf_newehdr – allocate and initialize a new ELF file header"
---

<p>gelf_newehdr – allocate and initialize a new ELF file header</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
void *gelf_newehdr(Elf *elf, int class);</code></pre><h2>DESCRIPTION</h2>
<p><b>gelf_newehdr</b>() allocates and initializes a new ELF header for <i>elf</i>, if a header does not already exist. When a new ELF header is created, all of its fields are zero-initialized.</p>

<p>The caller must specify the ELF class via <i>class</i>, which must be either:</p>
<dl> 
<dt><b>ELFCLASS32</b></dt> 
<dd>Request a 32-bit ELF file header.</dd> 
<dt><b>ELFCLASS64</b></dt> 
<dd>Request a 64-bit ELF file header.  </dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>Pointer to an ELF descriptor of kind <b>ELF_K_ELF</b>.  </dd> 
<dt><i>class</i></dt> 
<dd>The requested ELF class for the new header. Must be <b>ELFCLASS32</b> or <b>ELFCLASS64</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>gelf_newehdr</b>() will return a non-zero value. The ELF header of <i>elf</i> can be retrieved using <b>gelf_getehdr</b>(). <b>elf32_getehdr</b>() or <b>elf64_getehdr</b>() can also be used depending on the ELF class specified by <i>class</i>.</p>
<p>On failure, NULL is returned and elf_errno is set. If <i>elf</i> is NULL then NULL is returned without setting elf_errno.</p>
<p>In other libelf implementations the <b>gelf_newehdr</b>() return value may be a different type.</p>
 <h2>SEE ALSO</h2>
<p><b>elf32_getehdr</b>() <b>elf64_getehdr</b>() <b>gelf_getehdr</b>(3), <b>gelf_update_ehdr</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_newehdr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
