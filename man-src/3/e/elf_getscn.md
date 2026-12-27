---
title: "elf_getscn(3)"
name: "elf_getscn"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_getscn/"
description: "elf_getscn – retrieve a descriptor for an ELF section at a specified index."
---

<p>elf_getscn – retrieve a descriptor for an ELF section at a specified index.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf_Scn *elf_getscn(Elf *elf, size_t index);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_getscn</b> function retrieves a section descriptor for the section at the specified index in the ELF object referred to by <i>elf.</i></p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>An <i>Elf</i> pointer to the ELF object from which the section descriptor is to be retrieved.  </dd> 
<dt><i>index</i></dt> 
<dd>A <i>size_t</i> value representing the index of the section whose descriptor is to be retrieved. Section indices start at 0. The section at index 0 is always <b>SHT_NULL</b> and does not contain any data.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>elf_getscn</b> function returns a pointer to the <i>Elf_Scn</i> for the section at the specified index. If an error occurs, it returns NULL and sets an appropriate libelf error code.</p>
 <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_getscn ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>elf_errno</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
