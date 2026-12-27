---
title: "gelf_update_sym(3)"
name: "gelf_update_sym"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_update_sym/"
description: "gelf_update_sym – update a class-independent symbol table entry"
---

<p>gelf_update_sym – update a class-independent symbol table entry</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
int gelf_update_sym (Elf_Data *data, int ndx, GElf_Sym *src);</code></pre><h2>DESCRIPTION</h2>
<p>Copy a class-independent symbol table entry from <i>src</i> into the <b>SHT_SYMTAB</b> or <b>SHT_DYNSYM</b> section associated with <i>data</i> at entry index <i>ndx</i>.</p>
<p>The number of symbols in the symbol table can be calculated by dividing the size of the corresponding section (<b>sh_size</b> or <b>d_size</b>) by the size of a symbol table entry. The size of a symbol table entry can be obtained from <b>sh_entsize</b> or <b>gelf_fsize</b>(3).</p>
<p>If the corresponding ELF file contains more than 64K sections then <b>gelf_update_symshndx</b> should be used to update a symbol's section index in an extended section index table. See <b>gelf_update_symshndx</b>(3) for more information.</p>

 <h2>PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd><b>Elf_Data for a symbol table section with type</b> <b>SHT_SYMTAB</b> or <b>SHT_DYNSYM</b>.  </dd> 
<dt><i>ndx</i></dt> 
<dd>Zero-based index of the symbol table entry to be updated within <i>data</i>.  </dd> 
<dt><i>src</i></dt> 
<dd>Pointer to the caller-provided symbol table entry. For <b>ELFCLASS32</b> binaries, <b>st_value</b> and <b>st_size</b> should be able to fit within unsigned 32-bit values. <i>src</i> must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, this function returns a non-zero value and updates the symbol table entry at index <i>ndx</i> in <i>data</i>. The symbol table section associated with <i>data</i> will be flagged with <b>ELF_F_DIRTY</b>. On failure, zero is returned and elf_errno is set. If <i>data</i> is NULL, then zero is returned and elf_errno is not set.</p>
 <h2>SEE ALSO</h2>
<p><b>gelf_getsym</b>(3), <b>gelf_update_symshndx</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_update_sym ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
