---
title: "elf_fill(3)"
name: "elf_fill"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_fill/"
description: "elf_fill – Set fill byte used when constructing or editing ELF object files."
---

<p>elf_fill – Set fill byte used when constructing or editing ELF object files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
void elf_fill(int fill);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_fill</b> function sets the fill byte used by libelf to pad new gaps between ELF sections or data elements when an ELF object file is resized or realigned using <b>elf_update</b>. The default fill byte used by libelf is zero.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>fill</i></dt> 
<dd>The value used to fill gaps in future writes to ELF objects. This value should be between 0 and 255 (inclusive). Only the least significant 8 bits are used.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>elf_fill</b> returns no value.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_update</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_fill ()</td> <td>Thread safety</td> <td>MT-Unsafe race</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
