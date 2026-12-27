---
title: "gelf_getrela(3)"
name: "gelf_getrela"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_getrela/"
description: "gelf_getrel, gelf_getrela – retrieve relocation entries as class-independent structures"
---

<p>gelf_getrel, gelf_getrela – retrieve relocation entries as class-independent structures</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
GElf_Rel  *gelf_getrel (Elf_Data *data, int ndx, GElf_Rel  *dst);
GElf_Rela *gelf_getrela(Elf_Data *data, int ndx, GElf_Rela *dst);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gelf_getrel</b>() and <b>gelf_getrela</b>() functions translate the REL or RELA relocation entry at index <i>ndx</i> from <i>data</i> into a class-independent representation stored in <i>*dst</i>.</p>

<p><i>data</i> must be the <b>Elf_Data</b> of a section whose type matches the function being called: <b>SHT_REL</b> for <b>gelf_getrel</b>() and <b>SHT_RELA</b> for <b>gelf_getrela</b>().</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>Pointer to an <b>Elf_Data</b> for a SHT_REL or SHT_RELA relocation section.  </dd> 
<dt><i>ndx</i></dt> 
<dd>Zero-based index of the relocation entry within <i>data</i>.  </dd> 
<dt><i>dst</i></dt> 
<dd>Pointer to a caller-provided structure for storing the relocation: <b>GElf_Rel</b> for <b>gelf_getrel</b>() and <b>GElf_Rela</b> for <b>gelf_getrela</b>(). <i>dst</i> must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, returns <i>dst</i>. On failure, returns NULL and sets elf_errno. If <i>data</i> is NULL, then NULL is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_getdata</b>(3), <b>gelf_update_rel</b>(3), <b>gelf_update_rela</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_getrel (), gelf_getrela ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
