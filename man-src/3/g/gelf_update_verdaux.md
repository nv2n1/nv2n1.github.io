---
title: "gelf_update_verdaux(3)"
name: "gelf_update_verdaux"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_update_verdaux/"
description: "gelf_update_versym, gelf_update_verdef, gelf_update_verdaux, gelf_update_verneed, gelf_update_vernaux – modify class-independent symbol versioning records"
---

<p>gelf_update_versym, gelf_update_verdef, gelf_update_verdaux, gelf_update_verneed, gelf_update_vernaux – modify class-independent symbol versioning records</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
int gelf_update_versym (Elf_Data *data, int ndx, GElf_Versym  *src);
int gelf_update_verdef (Elf_Data *data, int offset, GElf_Verdef  *src);
int gelf_update_verdaux(Elf_Data *data, int offset, GElf_Verdaux *src);
int gelf_update_verneed(Elf_Data *data, int offset, GElf_Verneed *src);
int gelf_update_vernaux(Elf_Data *data, int offset, GElf_Vernaux *src);</code></pre><h2>DESCRIPTION</h2>
<p>These functions provide class-independent modification of GNU ELF symbol versioning sections. Each function copies the contents of the caller-supplied <i>src</i> into the symbol versioning entry at the specified index or offset within <i>data</i>.</p>

<dl> 
<dt><b>gelf_update_versym</b>()</dt> 
<dd>Write a symbol version index into the <b>SHT_GNU_versym</b> section associated with <i>data</i> at index <i>ndx</i>.  </dd> 
<dt><b>gelf_update_verdef</b>()</dt> 
<dd>Write a version definition entry into the <b>SHT_GNU_verdef</b> section associated with <i>data</i> at section offset <i>offset</i>.  </dd> 
<dt><b>gelf_update_verdaux</b>()</dt> 
<dd>Write a version definition auxiliary entry into the <b>SHT_GNU_verdef</b> section associated with <i>data</i> at section offset <i>offset</i>.  </dd> 
<dt><b>gelf_update_verneed</b>()</dt> 
<dd>Write a version needed entry into the <b>SHT_GNU_verneed</b> section associated with <i>data</i> at section offset <i>offset</i>.  </dd> 
<dt><b>gelf_update_vernaux</b>()</dt> 
<dd>Write a version needed auxiliary entry into the <b>SHT_GNU_verneed</b> section associated with <i>data</i> at section offset <i>offset</i>.  </dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd><b>Elf_Data</b> pointer corresponding to the appropriate GNU symbol versioning section.  </dd> 
<dt><i>ndx</i></dt> 
<dd>(For <b>gelf_update_versym</b>() only.) Zero-based index of the entry within <i>data</i>.  </dd> 
<dt><i>offset</i></dt> 
<dd>(For <b>gelf_update_verdef</b>(), <b>gelf_update_verdaux</b>(), <b>gelf_update_verneed</b>(), and <b>gelf_update_vernaux</b>().) Section-relative byte offset of the entry within <i>data</i>.  </dd> 
<dt><i>src</i></dt> 
<dd>Pointer to the caller-supplied symbol: <b>GElf_Versym</b>, <b>GElf_Verdef</b>, <b>GElf_Verdaux</b>, <b>GElf_Verneed</b>, or <b>GElf_Vernaux</b> as appropriate. This argument must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, these functions store the requested entry in <i>src</i>, mark the section corresponding to <i>data</i> with <b>ELF_F_DIRTY</b> and return a non-zero value. On failure, 0 is returned and elf_errno is set. If <i>data</i> is NULL, 0 is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>gelf_getverdaux</b>(3), <b>gelf_getverdef</b>(3), <b>gelf_getvernaux</b>(3), <b>gelf_getverneed</b>(3), <b>gelf_getversym</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_update_versym (), gelf_update_verdef (), gelf_update_verdaux (), gelf_update_verneed (), gelf_update_vernaux ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
