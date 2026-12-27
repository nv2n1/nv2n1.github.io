---
title: "elf_rand(3)"
name: "elf_rand"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_rand/"
description: "elf_rand – Set the offset for the next archive member in an ELF file."
---

<p>elf_rand – Set the offset for the next archive member in an ELF file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
size_t elf_rand(Elf *elf, size_t offset);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_rand</b>() function sets the current archive member offset for the ELF archive descriptor <i>elf</i> to <i>offset</i>.</p>
<p>This function is only valid when <i>elf</i> refers to an archive descriptor (i.e., its kind is <b>ELF_K_AR</b>).</p>
<p>Archive member offsets can be acquired from the <i>Elf_Arsym</i> array returned by <b>elf_getarsym</b>(3).</p>
<p>If the archive header at the given offset cannot be parsed or validated, then 0 is returned.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>A pointer to an ELF archive descriptor.  </dd> 
<dt><i>offset</i></dt> 
<dd>A byte offset to the archive header, indicating the desired member position.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the input <i>offset</i> if successful. Returns 0 if <i>elf</i> is NULL, is not an archive descriptor, or if an error occurs while reading the member at <i>offset</i>.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_getarsym</b>(3), <b>elf_next</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_rand ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
