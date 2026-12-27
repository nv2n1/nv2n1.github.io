---
title: "gelf_update_lib(3)"
name: "gelf_update_lib"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_update_lib/"
description: "gelf_update_lib – Update prelink library in table at the given index"
---

<p>gelf_update_lib – Update prelink library in table at the given index</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
int gelf_update_lib (Elf_Data *data, int ndx, GElf_Lib *src);</code></pre><h2>DESCRIPTION</h2>
<p>Copy a class-independent prelink library table entry from <i>src</i> into the <b>SHT_GNU_LIBLIST</b>. section associated with <i>data</i> at index <i>ndx</i>.</p>

<p><i>data</i> must be an <b>Elf_Data*</b> associated with a section of type <b>SHT_GNU_LIBLIST</b>. <i>data-&gt;d_type</i> should be <b>ELF_T_LIB</b>. <b>SHT_GNU_LIBLIST</b> sections are used by the prelink utility. See https://sourceware.org/gnu-gabi/prelink.txt for more information.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>Pointer to an <b>Elf_Data</b> associated with a section with type <b>SHT_GNU_LIBLIST</b>. <i>data-&gt;d_type</i> should be <b>ELF_T_LIB</b>.  </dd> 
<dt><i>ndx</i></dt> 
<dd>Zero-based index of the prelink library table entry to be updated within <i>data</i>.  </dd> 
<dt><i>src</i></dt> 
<dd>Pointer to a caller-provided prelink library table entry. <i>src</i> must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, this function returns a non-zero value and updates the prelink library table entry at index <i>ndx</i> in <i>data</i>. The section associated with <i>data</i> is flagged with <b>ELF_F_DIRTY</b>. On failure, zero is returned and elf_errno is set. If <i>data</i> is NULL, then zero is returned and elf_errno is not set.</p>
 <h2>SEE ALSO</h2>
<p><b>gelf_getlib</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_update_lib ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
 <h2>HISTORY</h2>
<p><b>gelf_update_lib</b> first appeared in elfutils 0.95. This function is an elfutils libelf extension and may not be available in other libelf implementations.</p>
