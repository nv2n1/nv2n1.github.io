---
title: "gelf_update_auxv(3)"
name: "gelf_update_auxv"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_update_auxv/"
description: "gelf_update_auxv – Update information in the auxiliary vector at the given index"
---

<p>gelf_update_auxv – Update information in the auxiliary vector at the given index</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
int gelf_update_auxv (Elf_Data *data, int ndx, GElf_auxv_t *src);</code></pre><h2>DESCRIPTION</h2>
<p>Copy a class-independent auxiliary vector entry from <i>src</i> into the <b>NT_AUXV</b> note associated with <i>data</i> at index <i>ndx</i>. See <b><a href="/docs/linux/man/3-getauxval/">getauxval</a></b>(3) for more information regarding the auxiliary vector.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>Pointer to an <b>Elf_Data</b> associated with an <b>NT_AUXV</b> ELF note. <i>data-&gt;d_type</i> should be <b>ELF_T_AUXV</b>. <b>NT_AUXV</b> notes are normally found in core files. The auxiliary vector can also be read directly from /proc/PID/auxv of a live process, in which case this function does not write back to <i>data</i> itself.  </dd> 
<dt><i>ndx</i></dt> 
<dd>Zero-based index of the auxiliary vector entry to be updated within <i>data</i>.  </dd> 
<dt><i>src</i></dt> 
<dd>Pointer to a caller-provided auxiliary vector entry. For <b>ELFCLASS32</b> binaries, <b>a_type</b> and <b>a_val</b> must fit within unsigned 32-bit values. <i>src</i> must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, this function returns a non-zero value, updates the auxiliary vector entry at index <i>ndx</i> in <i>data</i>, and marks the section or segment associated with <i>data</i> with <b>ELF_F_DIRTY</b>. On failure, zero is returned and elf_errno is set. If <i>data</i> is NULL, then zero is returned without setting elf_errno.</p>
 <h2>SEE ALSO</h2>
<p><b>gelf_getauxv</b>(3), <b><a href="/docs/linux/man/3-getauxval/">getauxval</a></b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_update_auxv ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
