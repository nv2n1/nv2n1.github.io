---
title: "elf_getbase(3)"
name: "elf_getbase"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_getbase/"
description: "elf_getbase – Retrieve the base offset for an ELF object file."
---

<p>elf_getbase – Retrieve the base offset for an ELF object file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
int64_t elf_getbase(Elf *elf);</code></pre><h2>DESCRIPTION</h2>
<p><b>elf_getbase</b> returns the file offset of the first byte of the ELF descriptor <i>elf</i>. If <i>elf</i> is a member of an archive and has ELF kind <b>ELF_K_AR</b>, the base offset is the offset of the ELF object within the archive. For other ELF object types the base offset is 0.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>The ELF descriptor.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Return the base offset of <i>elf</i> if its ELF kind is <b>ELF_K_AR</b>, otherwise return 0. If <i>elf</i> is NULL, return -1.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_getaroff</b>(3), <b>elf_rawelf</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_getbase ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
