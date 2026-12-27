---
title: "gelf_getsyminfo(3)"
name: "gelf_getsyminfo"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_getsyminfo/"
description: "gelf_getsyminfo – Retrieve class-independent additional symbol information from the symbol table at the given index"
---

<p>gelf_getsyminfo – Retrieve class-independent additional symbol information from the symbol table at the given index</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
GElf_Syminfo *gelf_getsyminfo (Elf_Data *data, int ndx, GElf_Syminfo *dst);</code></pre><h2>DESCRIPTION</h2>
<p>Copy the additional symbol information entry from <i>data</i> at index <i>ndx</i> into the class-independent <b>GElf_Syminfo</b> structure pointed to by <i>dst</i>.</p>
<p><i>data</i> should be associated with an ELF section with type <b>SHT_SUNW_syminfo</b> and data type <b>ELF_T_SYMINFO</b>. These types are Sun/Solaris extensions and are not typically used in GNU/Linux ELF files.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>Pointer to an <b>Elf_Data</b> for a section with type <b>SHT_SUNW_syminfo</b> and data type <b>ELF_T_SYMINFO</b>.  </dd> 
<dt><i>ndx</i></dt> 
<dd>Zero-based index of the additional symbol table information entry within <i>data</i>.  </dd> 
<dt><i>dst</i></dt> 
<dd>Pointer to a caller-provided structure for storing the additional symbol information entry. Must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, this function copies the requested additional symbol information entry into <i>*dst</i> and returns <i>dst</i>. On failure, NULL is returned and elf_errno is set. If <i>data</i> is NULL, then NULL is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>gelf_getsym</b>(3), <b>gelf_update_syminfo</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_getsyminfo ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
