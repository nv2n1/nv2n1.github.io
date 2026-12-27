---
title: "gelf_update_rela(3)"
name: "gelf_update_rela"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_update_rela/"
description: "gelf_update_rel, gelf_update_rela – copy class-independent relocation entries into a relocation section"
---

<p>gelf_update_rel, gelf_update_rela – copy class-independent relocation entries into a relocation section</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
int gelf_update_rel (Elf_Data *data, int ndx, GElf_Rel  *src);
int gelf_update_rela(Elf_Data *data, int ndx, GElf_Rela *src);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gelf_update_rel</b>() and <b>gelf_update_rela</b>() functions copy a class-independent REL or RELA relocation entry from <i>*src</i> into the SHT_REL or SHT_RELA section associated with <i>data</i> at entry index <i>ndx</i>.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd><b>Elf_Data</b> for a relocation section. The section must have sh_type <b>SHT_REL</b> for <b>gelf_update_rel</b>() or <b>SHT_RELA</b> for <b>gelf_update_rela</b>().  </dd> 
<dt><i>ndx</i></dt> 
<dd>Zero-based index of the relocation entry within <i>data</i>.  </dd> 
<dt><i>src</i></dt> 
<dd>Pointer to the caller-provided source entry: <b>GElf_Rel</b> for <b>gelf_update_rel</b>() and <b>GElf_Rela</b> for <b>gelf_update_rela</b>(). <i>src</i> must not be NULL. <p>For <b>ELFCLASS32</b> binaries, <i>r_offset</i> should fit in unsigned 32 bits. <i>r_addend</i> should fit in signed 32 bits. The <b>GELF_R_SYM</b> component of <i>r_info</i> should fit in 24 bits and the <b>GELF_R_TYPE</b> component should fit in 8 bits.</p>  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>gelf_update_rel</b>() and <b>gelf_update_rela</b>() copy <i>src</i> into <i>data</i>, flag the corresponding section with <b>ELF_F_DIRTY</b> and return a non-zero value. On failure, these functions return 0 and set elf_errno. If <i>src</i> is NULL, then 0 is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>gelf_getrel</b>(3), <b>gelf_getrela</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>

 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_update_rel (), gelf_update_rela ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
