---
title: "gelf_update_symshndx(3)"
name: "gelf_update_symshndx"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_update_symshndx/"
description: "gelf_update_symshndx – Update class-independent symbol information and extended section index in symbol table"
---

<p>gelf_update_symshndx – Update class-independent symbol information and extended section index in symbol table</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
int gelf_update_symshndx (Elf_Data *symdata, Elf_Data *shndxdata, int ndx, GElf_Sym *sym, Elf32_Word xshndx);</code></pre><h2>DESCRIPTION</h2>
<p>This function updates <i>symdata</i> and <i>shndxdata</i>, at index <i>ndx</i> with the class-independent symbol information from <i>sym</i> and the section index <i>xshndx</i>. <i>symdata</i> should be an <b>Elf_Data</b> pointer for an <b>SHT_SYMTAB</b> or <b>SHT_DYNSYM</b> section and <i>shndxdata</i> should be an <b>Elf_Data</b> pointer for an <b>SHT_SYMTAB_SHNDX</b> section.</p>
<p>The number of symbols in the symbol table can be calculated by dividing the size of <i>symdata</i> by the size of a symbol table entry. The size of <i>symdata</i> can be obtained from <i>symdata-&gt;d_size</i> or from the corresponding section header's <b>sh_size</b>. The size of a symbol table entry can be obtained from <b>gelf_fsize</b>() with <b>ELF_T_SYM</b> or from the corresponding section header's <b>sh_entsize</b>.</p>
<p>A <b>SHT_SYMTAB_SHNDX</b> section is present in ELF binaries when the number of sections is too large to be represented as an unsigned 16-bit value. In this case the <b>st_shndx</b> field of a <b>GElf_Sym</b> will be set to <b>SHN_XINDEX</b> to indicate that the symbol's section index can be found in the <b>SHT_SYMTAB_SHNDX</b> section. <i>shndxdata</i> for this section can be acquired using <b>elf_scnshndx</b>(3), <b>elf_getscn</b>(3), and <b>elf_getdata</b>(3). The number of entries in <i>shndxdata</i> must be equal to the number of entries in <i>symdata</i>. Entry <i>ndx</i> in <i>shndxdata</i> corresponds to entry <i>ndx</i> in <i>symdata</i>.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>symdata</i></dt> 
<dd>Pointer to <b>Elf_Data</b> for a section with type <b>SHT_SYMTAB</b> or <b>SHT_DYNSYM</b>.  </dd> 
<dt><i>shndxdata</i></dt> 
<dd>Pointer to <b>Elf_Data</b> for a section with type <b>SHT_SYMTAB_SHNDX</b>. <i>shndxdata</i> may be NULL. If <i>shndxdata</i> is NULL, then <i>xshndx</i> must be zero.  </dd> 
<dt><i>ndx</i></dt> 
<dd>Zero-based index of the symbol table entry and extended section index entry to be updated.  </dd> 
<dt><i>sym</i></dt> 
<dd>Pointer to a caller-provided symbol table entry. For <b>ELFCLASS32</b> binaries, <b>st_value</b> and <b>st_size</b> should be able to fit within unsigned 32-bit values. <i>sym</i> must not be NULL.  </dd> 
<dt><i>xshndx</i></dt> 
<dd>Updated extended section index entry to be associated with <i>sym</i>. Must be zero if <i>shndxdata</i> is NULL. If <i>sym-&gt;st_shndx</i> is not <b>SHN_XINDEX</b> then <i>xshndx</i> should be <b>SHN_UNDEF</b>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, a non-zero value is returned and the entries at index <i>ndx</i> in <i>symdata</i> and <i>shndxdata</i> (if not NULL) are updated with <i>sym</i> and <i>xshndx</i>, respectively. The sections associated with <i>symdata</i> and <i>shndxdata</i> are flagged with <b>ELF_F_DIRTY</b>. On failure, zero is returned, elf_errno is set. If <i>sym</i> is NULL, then NULL is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_getdata</b>(3), <b>elf_getscn</b>(3), <b>elf_scnshndx</b>(3), <b>gelf_fsize</b>(3), <b>gelf_getsymshndx</b>(3), <b>gelf_update_sym</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_update_symshndx ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
