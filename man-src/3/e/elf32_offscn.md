---
title: "elf32_offscn(3)"
name: "elf32_offscn"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf32_offscn/"
description: "elf32_offscn – retrieve a section descriptor by file offset for a 32-bit ELF file"
---

<p>elf32_offscn – retrieve a section descriptor by file offset for a 32-bit ELF file</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf_Scn *elf32_offscn(Elf *elf, off_t offset);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf32_offscn</b> function retrieves the section descriptor for the non-empty section at the specified file offset in the ELF32 object referred to by <i>elf.</i></p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>An <i>Elf pointer to the ELF object from which the section descriptor is to be retrieved.</i>  </dd> 
<dt><i>offset</i></dt> 
<dd>An <i>off_t</i> value representing the file offset of the section whose descriptor is to be retrieved.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>elf32_offscn</b> function returns a pointer to the <i>Elf_Scn</i> of the non-empty section with a sh_offset matching <i>offset.</i> If an error occurs, it returns NULL and sets an appropriate libelf error code.</p>
 <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf32_offscn ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>elf64_offscn</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5),</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
 <h2>HISTORY</h2>
<p><b>elf32_offscn</b> first appeared in elfutils 0.112. This elfutils libelf function may not be found in other libelf implementations.</p>
