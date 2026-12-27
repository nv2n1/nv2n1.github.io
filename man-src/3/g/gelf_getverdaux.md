---
title: "gelf_getverdaux(3)"
name: "gelf_getverdaux"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_getverdaux/"
description: "gelf_getversym, gelf_getverdef, gelf_getverdaux, gelf_getverneed, gelf_getvernaux – retrieve GNU symbol versioning entries"
---

<p>gelf_getversym, gelf_getverdef, gelf_getverdaux, gelf_getverneed, gelf_getvernaux – retrieve GNU symbol versioning entries</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
GElf_Versym  *gelf_getversym (Elf_Data *data, int ndx, GElf_Versym  *dst);
GElf_Verdef  *gelf_getverdef (Elf_Data *data, int offset, GElf_Verdef  *dst);
GElf_Verdaux *gelf_getverdaux(Elf_Data *data, int offset, GElf_Verdaux *dst);
GElf_Verneed *gelf_getverneed(Elf_Data *data, int offset, GElf_Verneed *dst);
GElf_Vernaux *gelf_getvernaux(Elf_Data *data, int offset, GElf_Vernaux *dst);</code></pre><h2>DESCRIPTION</h2>
<p>These functions provide class-independent access to GNU ELF symbol version information. The requested entry is retrieved from <i>data</i> and stored in the caller-supplied <i>dst</i>.</p>

<dl> 
<dt><b>gelf_getversym</b>()</dt> 
<dd>Retrieves the symbol version index at index <i>ndx</i> from the <b>SHT_GNU_versym</b> section associated with <i>data</i>.  </dd> 
<dt><b>gelf_getverdef</b>()</dt> 
<dd>Retrieves the version definition entry at section offset <i>offset</i> from the <b>SHT_GNU_verdef</b> section associated with <i>data</i>.  </dd> 
<dt><b>gelf_getverdaux</b>()</dt> 
<dd>Retrieves the version definition auxiliary entry at section offset <i>offset</i> from the <b>SHT_GNU_verdef</b> section associated with <i>data</i>.  </dd> 
<dt><b>gelf_getverneed</b>()</dt> 
<dd>Retrieves the version needed entry at section offset <i>offset</i> from the <b>SHT_GNU_verneed</b> section associated with <i>data</i>.  </dd> 
<dt><b>gelf_getvernaux</b>()</dt> 
<dd>Retrieves the version needed auxiliary entry at section offset <i>offset</i> from the <b>SHT_GNU_verneed</b> section associated with <i>data</i>.  </dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>Pointer to an <b>Elf_Data</b> corresponding to the appropriate GNU versioning section.  </dd> 
<dt><i>ndx</i></dt> 
<dd>(For <b>gelf_getversym</b>() only.) Zero-based index of the entry within <i>data</i>.</dd> 
<dt><i>offset</i></dt> 
<dd>(For <b>gelf_getverdef</b>(), <b>gelf_getverdaux</b>(), <b>gelf_getverneed</b>(), and <b>gelf_getvernaux</b>().) Section-relative byte offset of the entry within <i>data</i>.  </dd> 
<dt><i>dst</i></dt> 
<dd>Pointer to a caller-provided entry of the appropriate type: <b>GElf_Versym</b>, <b>GElf_Verdef</b>, <b>GElf_Verdaux</b>, <b>GElf_Verneed</b>, or <b>GElf_Vernaux</b>. This argument must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, these functions store the requested entry in <i>dst</i> and return <i>dst</i>. On failure, these functions return NULL and set elf_errno. If <i>data</i> is NULL, then NULL is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>gelf_update_verdaux</b>(3), <b>gelf_update_verdef</b>(3), <b>gelf_update_vernaux</b>(3), <b>gelf_update_verneed</b>(3), <b>gelf_update_versym</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>

 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_getversym (), gelf_getverdef (), gelf_getverdaux(), gelf_getverneed (), gelf_getvernaux ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
