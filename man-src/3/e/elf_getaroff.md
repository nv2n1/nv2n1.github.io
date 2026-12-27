---
title: "elf_getaroff(3)"
name: "elf_getaroff"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_getaroff/"
description: "elf_getaroff – retrieve the offset of an archive member header"
---

<p>elf_getaroff – retrieve the offset of an archive member header</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
int64_t elf_getaroff(Elf *elf);</code></pre><h2>DESCRIPTION</h2>
<p>Return the file offset, in bytes, of the archive member header currently referred to by an ELF descriptor. This is the offset of the member header in the parent archive file. This offset can be used with <b>elf_rand</b>.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>Elf descriptor referring to a member of an archive file header.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Return the file offset, in bytes, of the archive member header referred to by <i>elf</i>. If <i>elf</i> is NULL or is not a member of an archive, return -1.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_begin</b>(3), <b>elf_next</b>(3), <b>elf_rand</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_getaroff ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
 <h2>HISTORY</h2>
<p><b>elf_getaroff</b> first appeared in elfutils 0.114. This elfutils libelf function may not be found in other libelf implementations.</p>
