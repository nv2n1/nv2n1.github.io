---
title: "elf_kind(3)"
name: "elf_kind"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_kind/"
description: "elf_kind – Determine the type of file represented by an ELF descriptor."
---

<p>elf_kind – Determine the type of file represented by an ELF descriptor.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf_Kind elf_kind(Elf *elf);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_kind</b> function determines the file type of the file represented by <i>elf</i>. This type identifies whether the descriptor represents an ELF object, an archive member, or some other type of file.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>The ELF descriptor.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>The file type of the file represented by <i>elf</i>. The possible return value are</p>
 <dl> 
<dt><b>ELF_K_NONE</b></dt> 
<dd>Unknown file type.  </dd> 
<dt><b>ELF_K_AR</b></dt> 
<dd>Archive member.  </dd> 
<dt><b>ELF_K_COFF</b></dt> 
<dd>COFF object file. COFF is not supported by elfutils libelf.  </dd> 
<dt><b>ELF_K_ELF</b></dt> 
<dd>ELF object file.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ar/">ar</a></b>(1), <b><a href="/docs/linux/man/1-ranlib/">ranlib</a></b>(1), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_kind ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
