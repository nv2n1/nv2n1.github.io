---
title: "gelf_update_move(3)"
name: "gelf_update_move"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_update_move/"
description: "gelf_update_move – Update class-independent move structure at the given index"
---

<p>gelf_update_move – Update class-independent move structure at the given index</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
int gelf_update_move (Elf_Data *data, int ndx, GElf_Move *src);</code></pre><h2>DESCRIPTION</h2>
<p>This function copies a class-independent move structure from <i>src</i> into the <b>SHT_SUNW_move</b> section associated with <i>data</i> at entry index <i>ndx</i>.</p>
<p><i>data</i> should be associated with an ELF section with type <b>SHT_SUNW_move</b> section. <i>data-&gt;d_type</i> should be <b>ELF_T_MOVE</b>. These types are Sun/Solaris extensions and are not typically used in GNU/Linux ELF files.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>Pointer to an <b>Elf_Data</b> associated with a <b>SHT_SUNW_move</b> section. <i>data-&gt;d_type</i> should be <b>ELF_T_MOVE</b>.  </dd> 
<dt><i>ndx</i></dt> 
<dd>Zero-based index of the move structure entry to be updated within <i>data</i>.  </dd> 
<dt><i>src</i></dt> 
<dd>Pointer to a caller-provided move structure. For <b>ELFCLASS32</b> binaries, <b>m_info</b> and <b>m_poffset</b> should be able to fit within unsigned 32-bit values. The <b>GELF_M_SIZE</b> component of <b>m_info</b> should fit in unsigned 8 bits and the <b>GELF_M_SYM</b> component should fit in unsigned 24 bits. <i>src</i> must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, this function returns a non-zero value and updates the move entry at index <i>ndx</i> in <i>data</i>. The section associated with <i>data</i> is flagged with <b>ELF_F_DIRTY</b>. On failure, zero is returned and elf_errno is set. If <i>data</i> is NULL, then zero is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>gelf_getmove</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_update_move ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
