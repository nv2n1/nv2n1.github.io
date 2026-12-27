---
title: "elf_end(3)"
name: "elf_end"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_end/"
description: "elf_end – Release resources associated with an ELF descriptor."
---

<p>elf_end – Release resources associated with an ELF descriptor.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
int elf_end(Elf *elf);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_end</b> function releases resources associated with an ELF descriptor previously returned by <b>elf_begin</b>. It decrements the ELF descriptor’s internal reference count by one. When this count reaches zero, the resources associated with the descriptor are freed and the descriptor is invalidated. If <i>elf</i> is not an archive member with ELF kind <b>ELF_K_AR</b>, the internal reference count is increased by one each time <i>elf</i> is passed to <b>elf_begin</b> as the <i>ref</i> argument.</p>
<p>An ELF descriptor whose reference count reaches zero is invalidated. Further operations on the descriptor will result in undefined behavior.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>The ELF descriptor (may be NULL).  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Return the ELF descriptor's current internal reference count after decrementing. A return value of zero indicates the ELF descriptor is now invalidated. If <i>elf</i> is NULL, then <b>elf_end</b> also returns 0.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_begin</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_end ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
