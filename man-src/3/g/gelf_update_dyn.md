---
title: "gelf_update_dyn(3)"
name: "gelf_update_dyn"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_update_dyn/"
description: "gelf_update_dyn – Update class-independent information in the dynamic table at the given index"
---

<p>gelf_update_dyn – Update class-independent information in the dynamic table at the given index</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
int gelf_update_dyn (Elf_Data *data, int ndx, GElf_Dyn *src);</code></pre><h2>DESCRIPTION</h2>
<p>Copy a class-independent dynamic table entry from <i>src</i> into the <b>SHT_DYNAMIC</b> section associated with <i>data</i> at index <i>ndx</i>.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>Pointer to an <b>Elf_Data</b> associated with a section with type <b>SHT_DYNAMIC</b>. <i>data-&gt;d_type</i> should be <b>ELF_T_DYN</b>.  </dd> 
<dt><i>ndx</i></dt> 
<dd>Zero-based index of the dynamic table entry to be updated within <i>data</i>.  </dd> 
<dt><i>src</i></dt> 
<dd>Pointer to a caller-provided dynamic table entry. For <b>ELFCLASS32</b> binaries, <b>d_tag</b> should be able to fit within a signed 32-bit value while <b>d_val</b> and <b>d_ptr</b> should be able to fit within unsigned 32-bit values. <i>src</i> must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, this function returns a non-zero value and updates the dynamic table entry at index <i>ndx</i> in <i>data</i>. The dynamic table associated with <i>data</i> is flagged with <b>ELF_F_DIRTY</b>. On failure, zero is returned and elf_errno is set. If <i>data</i> is NULL, then zero is returned and elf_errno is not set.</p>
 <h2>SEE ALSO</h2>
<p><b>gelf_getdyn</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_update_dyn ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
