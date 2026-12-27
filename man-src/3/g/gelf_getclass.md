---
title: "gelf_getclass(3)"
name: "gelf_getclass"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_getclass/"
description: "gelf_getclass – return the ELF class (32-bit or 64-bit) for an object"
---

<p>gelf_getclass – return the ELF class (32-bit or 64-bit) for an object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
int gelf_getclass(Elf *elf);</code></pre><h2>DESCRIPTION</h2>
<p><b>gelf_getclass</b>() returns the class of the ELF object referenced by <i>elf</i>. The class of a valid ELF file will be one of:</p>
<dl> 
<dt><b>ELFCLASS32</b></dt> 
<dd>The object is a 32-bit ELF class.</dd> 
<dt><b>ELFCLASS64</b></dt> 
<dd>The object is a 64-bit ELF class.</dd>
</dl>
<p>If <i>elf</i> does not denote a valid ELF object, or the class cannot be determined, <b>ELFCLASSNONE</b> is returned.</p>
 <h2>RETURN VALUE</h2>
<p>Returns <b>ELFCLASS32</b> or <b>ELFCLASS64</b> on success. If <i>elf</i> is NULL or does not refer to a valid ELF binary with kind <b>ELF_K_ELF</b>, then <b>ELFCLASSNONE</b> is returned.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_kind</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_getclass ()</td> <td>Thread safety</td> <td>MT-unsafe race</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
