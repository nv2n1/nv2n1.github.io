---
title: "gelf_getmove(3)"
name: "gelf_getmove"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_getmove/"
description: "gelf_getmove – Get move structure at the given index"
---

<p>gelf_getmove – Get move structure at the given index</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
GElf_Move *gelf_getmove (Elf_Data *data, int ndx, GElf_Move *dst);</code></pre><h2>DESCRIPTION</h2>
<p>Copy a move structure at index <i>ndx</i> from a <b>SHT_SUNW_move</b> section associated with <i>data</i> into a class-independent representation stored in <i>*dst</i>.</p>
<p><i>data</i> should be associated with an ELF section with type <b>SHT_SUNW_move</b> section. <i>data-&gt;d_type</i> should be <b>ELF_T_MOVE</b>. These types are Sun/Solaris extensions and are not typically used in GNU/Linux ELF files.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>Pointer to an <b>Elf_Data</b> of an <b>SHT_SUNW_move</b> section. <i>data-&gt;d_type</i> should be <b>ELF_T_MOVE</b>.  </dd> 
<dt><i>ndx</i></dt> 
<dd>Zero-based index of the move structure in <i>data</i>.  </dd> 
<dt><i>dst</i></dt> 
<dd>Pointer to a caller-provided structure for storing the requested move entry. <i>dst</i> must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, this function stores the requested move structure in <i>dst</i> and returns <i>dst</i>. On failure, NULL is returned and elf_errno is set. If <i>data</i> is NULL, then NULL is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>gelf_update_move</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_getmove ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
