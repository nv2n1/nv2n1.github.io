---
title: "gelf_getsymshndx(3)"
name: "gelf_getsymshndx"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_getsymshndx/"
description: "gelf_getsymshndx – Retrieve symbol information and separate section index from the symbol table at the given index."
---

<p>gelf_getsymshndx – Retrieve symbol information and separate section index from the symbol table at the given index.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
GElf_Sym *gelf_getsymshndx (Elf_Data *symdata, Elf_Data *shndxdata, int ndx, GElf_Sym *sym, Elf32_Word *xshndx);</code></pre><h2>DESCRIPTION</h2>
<p>This function retrieves the symbol information for a symbol at index <i>ndx</i> in <i>symdata</i> of a section with type <b>SHT_SYMTAB</b> and stores it in <i>sym</i>. This function also retrieves the symbol's extended section index from <b>shndxdata</b> of a section with type <b>SHT_SYMTAB_SHNDX</b> and stores it in <i>xshndx</i>.</p>
<p><i>xshndx</i> will contain a non-zero value only for the symbols which have an <i>st_shndx</i> value of <b>SHN_XINDEX</b>. See <b>EXAMPLE</b> below.</p>
<p>The number of symbols in the symbol table can be calculated by dividing the size of <i>symdata</i> by the size of a symbol table entry. The size of <i>symdata</i> can be obtained from <i>symdata-&gt;d_size</i> or from the corresponding section header's <b>sh_size</b>. The size of a symbol table entry can be obtained from <b>gelf_fsize</b>(3) with <b>ELF_T_SYM</b> or from the corresponding section header's <b>sh_entsize</b>.</p>
<p>A <b>SHT_SYMTAB_SHNDX</b> section is present in ELF binaries when the number of sections is too large to be represented as an unsigned 16-bit value. In this case the <b>st_shndx</b> field of a <b>GElf_Sym</b> will be set to <b>SHN_XINDEX</b> to indicate that the symbol's section index can be found in the <b>SHT_SYMTAB_SHNDX</b> section. <i>shndxdata</i> for this section can be acquired using <b>elf_scnshndx</b>(3), <b>elf_getscn</b>(3), and <b>elf_getdata</b>(3). The number of entries in <i>shndxdata</i> must be equal to the number of entries in <i>symdata</i>. Entry <i>ndx</i> in <i>shndxdata</i> corresponds to entry <i>ndx</i> in <i>symdata</i>.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>symdata</i></dt> 
<dd>Pointer to <b>Elf_Data</b> for a <b>SHT_SYMTAB</b> section.  </dd> 
<dt><i>shndxdata</i></dt> 
<dd>Pointer to <b>Elf_Data</b> for a <b>SHT_SYMTAB_SHNDX</b> section. May be NULL.  </dd> 
<dt><i>ndx</i></dt> 
<dd>Zero-based index of the symbol table entry in <b>symdata</b> and extended section index entry in <b>shndxdata</b>.  </dd> 
<dt><i>sym</i></dt> 
<dd>Pointer to a caller-provided <b>GElf_Sym</b> structure for storing the symbol table entry. Must not be NULL.  </dd> 
<dt><i>xshndx</i></dt> 
<dd>Pointer to a caller-provided <b>Elf32_Word</b> for storing the extended section index associated with the symbol. May be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, this function updates <i>sym</i> and <i>xshndx</i> (if not NULL) and returns <i>sym</i>. On failure, it returns NULL and sets elf_errno. If <i>symdata</i> is NULL, then NULL is returned and elf_errno is not set. <i>xshndx</i> is set only if both itself and <i>shndxdata</i> are not NULL.</p>
 <h2>EXAMPLE</h2>
<pre>  GElf_Sym sym;
  Elf32_Word shndx;
  /* If the symbol uses an extended section index, gelf_getsymshndx stores
     it in shndx.  Otherwise the symbol's section index is taken directly
     from sym.st_shndx.  */
  if (gelf_getsymshndx (symdata, shndxdata, ndx, &amp;sym, &amp;shndx) != NULL
      &amp;&amp; sym.st_shndx != SHN_XINDEX)
    shndx = sym.st_shndx;</pre>
 <h2>SEE ALSO</h2>
<p><b>elf_getdata</b>(3), <b>elf_getscn</b>(3), <b>elf_scnshndx</b>(3), <b>gelf_fsize</b>(3), <b>gelf_getsym</b>(3), <b>gelf_update_symshndx</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_getsymshndx ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
