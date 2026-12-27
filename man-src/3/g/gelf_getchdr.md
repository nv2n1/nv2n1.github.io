---
title: "gelf_getchdr(3)"
name: "gelf_getchdr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_getchdr/"
description: "gelf_getchdr – retrieve the class-independent compression header for an ELF section with compressed data."
---

<p>gelf_getchdr – retrieve the class-independent compression header for an ELF section with compressed data.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
GElf_Chdr *gelf_getchdr (Elf_Scn *scn, GElf_Chdr *dest);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve the class-independent compression header for section <i>scn</i> with compressed data and store it in <i>dest</i>. Sections with compressed data are indicated with the <b>SHF_COMPRESSED</b> flag. See <b>libelf</b>(3) for more information regarding the compression header.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>scn</i></dt> 
<dd>Section whose compression header will be retrieved. The section's <b>SHF_COMPRESSED</b> flag must be set.  </dd> 
<dt><i>dest</i></dt> 
<dd>Pointer to a caller-provided <b>GElf_Chdr</b> structure that will receive the class-independent compression header for <i>scn</i>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, this function returns <i>dest</i>. On failure, it returns NULL and sets elf_errno. If <i>scn</i> is NULL, then NULL is returned and elf_errno is not set.</p>
 <h2>SEE ALSO</h2>
<p><b>elf32_getchdr</b>(3), <b>elf64_getchdr</b>(3), <b>elf_compress</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_getchdr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
 <h2>HISTORY</h2>
<p><b>gelf_getchdr</b> first appeared in elfutils 0.165.</p>
