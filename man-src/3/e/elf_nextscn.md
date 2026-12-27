---
title: "elf_nextscn(3)"
name: "elf_nextscn"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_nextscn/"
description: "elf_nextscn – Return the next section in an ELF descriptor."
---

<p>elf_nextscn – Return the next section in an ELF descriptor.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf_Scn *elf_nextscn(Elf *elf, Elf_Scn *scn);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_nextscn</b>() function returns a handle to the next section in the ELF object descriptor <i>elf</i>. If <i>scn</i> is NULL, the first section (with index 1) is returned. Section index 0 is reserved and skipped.</p>
<p>If <i>scn</i> is not NULL, the section immediately following it is returned. If there are no further sections, NULL is returned.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>A pointer to an ELF descriptor.</dd> 
<dt><i>scn</i></dt> 
<dd>A section handle returned by <b>elf_getscn</b>(3), or NULL to begin iteration.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the next <b>Elf_Scn</b> structure in the section list, or NULL if there are no more sections or if <i>elf</i> is NULL.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_getscn</b>(3), <b>elf_newscn</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_nextscn ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
