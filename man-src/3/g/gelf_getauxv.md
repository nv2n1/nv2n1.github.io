---
title: "gelf_getauxv(3)"
name: "gelf_getauxv"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_getauxv/"
description: "gelf_getauxv – Get class-independent information from auxiliary vector at the given index"
---

<p>gelf_getauxv – Get class-independent information from auxiliary vector at the given index</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
GElf_auxv_t *gelf_getauxv (Elf_Data *data, int ndx, GElf_auxv_t *dst);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve an auxiliary vector entry from <i>data</i> at index <i>ndx</i> and store it in the class-independent representation pointed to by <i>dst</i>.</p>

<p><i>data</i> must be an <b>Elf_Data*</b> associated with an ELF note of type <b>NT_AUXV</b> and must have its <b>d_type</b> set to <b>ELF_T_AUXV</b>. <b>elf_getdata_rawchunk</b>(3) can be used to acquire an <b>Elf_Data*</b> with a <b>d_type</b> of <b>ELF_T_AUXV</b>. <b>NT_AUXV</b> notes are normally found in core files. The auxiliary vector can be also be read directly from /proc/PID/auxv.</p>
<p>See <b><a href="/docs/linux/man/3-getauxval/">getauxval</a></b>(3) for more information regarding the auxiliary vector.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>Pointer to an <b>Elf_Data</b> of a note with type <b>NT_AUXV</b> and must have its <b>d_type</b> set to <b>ELF_T_AUXV</b>. See <b>elf_getdata_rawchunk</b>(3) for more information.  </dd> 
<dt><i>ndx</i></dt> 
<dd>Index of the requested auxiliary vector entry within <i>data</i>.  </dd> 
<dt><i>dst</i></dt> 
<dd>Pointer to a caller-provided <b>GElf_auxv_t</b> structure for storing the requested auxiliary vector entry. Must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, this function updates <i>dst</i> with the requested auxiliary vector entry and returns <i>dst</i>. On failure, it returns NULL and sets elf_errno. If <i>data</i> is NULL, then NULL is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_getdata_rawchunk</b>(3), <b><a href="/docs/linux/man/3-getauxval/">getauxval</a></b>(3) <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_getauxv ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
 <h2>HISTORY</h2>
<p><b>gelf_getauxv</b> first appeared in elfutils 0.130. This function is an elfutils libelf extension and may not be available in other libelf implementations.</p>
