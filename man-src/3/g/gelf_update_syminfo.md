---
title: "gelf_update_syminfo(3)"
name: "gelf_update_syminfo"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_update_syminfo/"
description: "gelf_update_syminfo – Update additional symbol information in the symbol table at the given index"
---

<p>gelf_update_syminfo – Update additional symbol information in the symbol table at the given index</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
int gelf_update_syminfo (Elf_Data *data, int ndx, GElf_Syminfo *src);</code></pre><h2>DESCRIPTION</h2>
<p>Copy a class-independent additional symbol information entry from <i>src</i> into the <b>SHT_SUNW_syminfo</b> section associated with <i>data</i> at entry index <i>ndx</i>.</p>
<p><i>data</i> should be associated with an ELF section with type <b>SHT_SUNW_syminfo</b> and data type <b>ELF_T_SYMINFO</b>. These types are Sun/Solaris extensions and are not typically used in GNU/Linux ELF files.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>Pointer to an <b>Elf_Data</b> associated with an ELF section with type for a section with type <b>SHT_SUNW_syminfo</b> and data type <b>ELF_T_SYMINFO</b>.  </dd> 
<dt><i>ndx</i></dt> 
<dd>Zero-based index of the entry in <i>data</i> to be updated.  </dd> 
<dt><i>src</i></dt> 
<dd>Pointer to a caller-provided additional symbol information entry. Must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, this function returns a non-zero value and updates <i>data</i> with <i>src</i> at index <i>ndx</i>. The section associated with <i>data</i> is flagged with <b>ELF_F_DIRTY</b>. On failure, zero is returned and elf_errno is set. If <i>data</i> is NULL, then zero is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>gelf_getsym</b>(3), <b>gelf_getsyminfo</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_update_syminfo ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
