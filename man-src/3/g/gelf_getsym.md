---
title: "gelf_getsym(3)"
name: "gelf_getsym"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_getsym/"
description: "gelf_getsym – Retrieve class-independent symbol information from the symbol table at the given index"
---

<p>gelf_getsym – Retrieve class-independent symbol information from the symbol table at the given index</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
GElf_Sym *gelf_getsym (Elf_Data *data, int ndx, GElf_Sym *dst);</code></pre><h2>DESCRIPTION</h2>
<p>Translate the symbol table entry at index <i>ndx</i> from <i>data</i> into a class-independent representation stored in <i>*dst</i>.</p>

<p><i>data</i> must be the <b>Elf_Data</b> of a section with type <b>SHT_SYMTAB</b> or <b>SHT_DYNSYM</b>.</p>
<p>The number of symbols in the symbol table can be calculated by dividing the size of the corresponding section (<b>sh_size</b> or <b>d_size</b>) by the size of a symbol table entry. The size of a symbol table entry can be obtained from <b>sh_entsize</b> or <b>gelf_fsize</b>(3).</p>
<p>If the corresponding elf contains more than 64K sections then <b>gelf_getsymshndx</b> should be used to retrieve a symbol's section index. See <b>gelf_getsymshndx</b>(3) for more information.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>Pointer to an <b>Elf_Data</b> of a <b>SHT_SYMTAB</b> or <b>SHT_DYNSYM</b> section.  </dd> 
<dt><i>ndx</i></dt> 
<dd>Zero-based index of the symbol table entry within <i>data</i>.  </dd> 
<dt><i>dst</i></dt> 
<dd>Pointer to a caller-provided structure for storing the symbol table entry. <i>dst</i> must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, this function returns <i>dst</i>. On failure, it returns NULL and sets elf_errno. If <i>data</i> is NULL, then NULL is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>gelf_getdyn</b>(3), <b>gelf_getsymshndx</b>(3), <b>gelf_update_sym</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_getsym ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
