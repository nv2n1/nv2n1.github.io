---
title: "gelf_getdyn(3)"
name: "gelf_getdyn"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_getdyn/"
description: "gelf_getdyn – Get class-independent information from dynamic table at the given index"
---

<p>gelf_getdyn – Get class-independent information from dynamic table at the given index</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
GElf_Dyn *gelf_getdyn (Elf_Data *data, int ndx, GElf_Dyn *dst);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve a dynamic table entry from <i>data</i> at index <i>ndx</i> and store it in a class-independent representation pointed to by <i>dst</i>.</p>

<p><i>data</i> must be an <b>Elf_Data*</b> associated with a section of type <b>SHT_DYNAMIC</b></p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>Pointer to an <b>Elf_Data</b> of a section with type <b>SHT_DYNAMIC</b>. <i>data-&gt;d_type</i> should be <b>ELF_T_DYN</b>.  </dd> 
<dt><i>ndx</i></dt> 
<dd>Zero-based index of the requested dynamic table entry within <i>data</i>.  </dd> 
<dt><i>dst</i></dt> 
<dd>Pointer to a caller-provided <b>GElf_Dyn</b> structure for storing the requested dynamic table entry. Must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, this function updates <i>dst</i> with the requested dynamic table entry and returns <i>dst</i>. On failure, it returns NULL and sets elf_errno. If <i>data</i> is NULL, then NULL is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>gelf_update_dyn</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_getdyn ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
