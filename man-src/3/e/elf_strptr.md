---
title: "elf_strptr(3)"
name: "elf_strptr"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_strptr/"
description: "elf_strptr – Return a pointer to a string in a string table section"
---

<p>elf_strptr – Return a pointer to a string in a string table section</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
char *elf_strptr(Elf *elf, size_t section_index, size_t offset);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_strptr</b>() function returns a pointer to a null-terminated string located at <i>offset</i> bytes from the beginning of the string table section identified by <i>section_index</i>. The section must be of type <b>SHT_STRTAB</b>.</p>
<p>This function validates the provided offset against the size of the string table and ensures the string is null-terminated. It transparently handles both uncompressed and compressed sections.</p>
<p>If the ELF descriptor is not backed by memory mapping, or the section has not been loaded yet, the function will read and initialize the necessary data from the file.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>Pointer to an ELF descriptor.  </dd> 
<dt><i>section_index</i></dt> 
<dd>The index of the string table section (of type <b>SHT_STRTAB</b>).  </dd> 
<dt><i>offset</i></dt> 
<dd>The byte offset from the beginning of the string table section where the desired string is located.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the string within the string table if successful. Returns <b>NULL</b> on error.</p>
 <h2>SEE ALSO</h2>
<p><b>elf</b>(3), <b>elf_getscn</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_strptr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
