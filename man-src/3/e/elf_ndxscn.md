---
title: "elf_ndxscn(3)"
name: "elf_ndxscn"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_ndxscn/"
description: "elf_ndxscn – retrieve the index of a descriptor for an ELF file section"
---

<p>elf_ndxscn – retrieve the index of a descriptor for an ELF file section</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
size_t elf_ndxscn(Elf_Scn *scn);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_ndxscn</b> function retrieves the index of the section descriptor referred to by <i>scn.</i></p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>scn</i></dt> 
<dd>An <i>Elf_Scn</i> pointer to the section descriptor whose index is to be retrieved.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>elf_ndxscn</b> function returns the index of the section descriptor. If <i>scn</i> is NULL, it returns <b>SHN_UNDEF.</b> <b>SHN_UNDEF</b> is zero.</p>
 <h2>SEE ALSO</h2>
<p><b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_ndxscn ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
