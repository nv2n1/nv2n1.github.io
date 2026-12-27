---
title: "elf_rawfile(3)"
name: "elf_rawfile"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_rawfile/"
description: "elf_rawfile – Retrieve a pointer to the entire raw ELF file image"
---

<p>elf_rawfile – Retrieve a pointer to the entire raw ELF file image</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
char *elf_rawfile(Elf *elf, size_t *ptr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_rawfile</b>() function returns a pointer to the entire contents of the ELF file represented by <i>elf</i>. This data is unprocessed and includes everything from the ELF header to the final byte.</p>
<p>If the ELF descriptor was opened from memory or the file has already been memory-mapped or fully read, this function returns a pointer to the internal buffer.</p>
<p>If the ELF data has not yet been read or mapped, it is loaded on demand.</p>
<p>If <i>ptr</i> is non-NULL, the total size in bytes of the raw file is stored in <i>*ptr</i>.</p>
<p>The returned buffer is read-only and managed internally by libelf. The application must not modify or free it.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>A handle previously returned by <b>elf_begin</b>(3)<b>.</b>  </dd> 
<dt><i>ptr</i></dt> 
<dd>If not <b>NULL</b>, receives the size in bytes of the ELF file.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the start of the ELF file data. On failure, <b>NULL</b> is returned and <i>*ptr</i> (if non-NULL) is set to 0.</p>
 <h2>SEE ALSO</h2>
<p><b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_rawfile ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
