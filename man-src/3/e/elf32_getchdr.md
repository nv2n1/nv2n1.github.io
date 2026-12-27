---
title: "elf32_getchdr(3)"
name: "elf32_getchdr"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf32_getchdr/"
description: "elf32_getchdr, elf64_getchdr – retrieve the compression header for a section from a 32-bit or 64-bit ELF object file."
---

<p>elf32_getchdr, elf64_getchdr – retrieve the compression header for a section from a 32-bit or 64-bit ELF object file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf32_Chdr *elf32_getchdr(Elf_Scn *scn);
Elf64_Chdr *elf64_getchdr(Elf_Scn *scn);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve the compression header for a section with compressed data. Sections with compressed data are indicated with the <b>SHF_COMPRESSED</b> flag. See <b>libelf</b>(3) for more information regarding the compression header.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>scn</i></dt> 
<dd>Section whose compression header will be retrieved. The section's <b>SHF_COMPRESSED</b> flag must be set.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, return a pointer to the compression header. On failure, return NULL and set a libelf error code.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_compress</b>(3), <b>elf_errno</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf32_getchdr (), elf64_getchdr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
 <h2>HISTORY</h2>
<p><b>elf32_getchdr</b> first appeared in elfutils 0.165.</p>
