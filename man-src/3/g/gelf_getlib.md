---
title: "gelf_getlib(3)"
name: "gelf_getlib"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_getlib/"
description: "gelf_getlib – Get prelink library from table at the given index"
---

<p>gelf_getlib – Get prelink library from table at the given index</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
GElf_Lib *gelf_getlib (Elf_Data *data, int ndx, GElf_Lib *dst);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve a prelink library table entry from <i>data</i> at index <i>ndx</i> and store it in the class-independent representation pointed to by <i>dst</i>.</p>

<p><i>data</i> must be an <b>Elf_Data*</b> associated with a section of type <b>SHT_GNU_LIBLIST</b>. <i>data-&gt;d_type</i> should be <b>ELF_T_LIB</b>. <b>SHT_GNU_LIBLIST</b> sections are used by the prelink utility. See https://sourceware.org/gnu-gabi/prelink.txt for more information.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>Pointer to an <b>Elf_Data</b> of a section with type <b>SHT_GNU_LIBLIST</b>. <i>data-&gt;d_type</i> should be <b>ELF_T_LIB</b>.  </dd> 
<dt><i>ndx</i></dt> 
<dd>Zero-based index of the requested prelink library table entry within <i>data</i>.  </dd> 
<dt><i>dst</i></dt> 
<dd>Pointer to a caller-provided <b>GElf_Lib</b> structure for storing the requested prelink library table entry. Must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, this function updates <i>dst</i> with the requested prelink library table entry and returns <i>dst</i>. On failure, it returns NULL and sets elf_errno. If <i>data</i> is NULL, then NULL is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>gelf_update_lib</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_getlib ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
 <h2>HISTORY</h2>
<p><b>gelf_getlib</b> first appeared in elfutils 0.95. This function is an elfutils libelf extension and may not be available in other libelf implementations.</p>
