---
title: "elf_getarsym(3)"
name: "elf_getarsym"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_getarsym/"
description: "elf_getarsym – retrieve archive symbol table"
---

<p>elf_getarsym – retrieve archive symbol table</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf_Arsym *elf_getarsym(Elf *elf, size_t *narsyms);"</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve the archive symbol table from the archive file associated with <i>elf</i>.</p>

<p>If the archive contains a symbol table, <b>elf_getarsym()</b> returns a pointer to an array of <b>Elf_Arsym</b> structures describing each symbol. Also store the number of symbols in this array in <i>narsyms</i> if not NULL.</p>
<p><b>Elf_Arsym</b> has the following layout:</p>

<pre>typedef struct {
  char   *as_name;   /* Symbol name (null-terminated). */
  int64_t as_off;    /* File offset of defining archive member. */
  uint64_t as_hash;  /* Hash value of symbol name. */
} Elf_Arsym;</pre>
<p>The last entry in the archive symbol table is the special entry { NULL, 0, ~0L}. This can be used to find the end of the table if <i>narsyms</i> is NULL.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>An ELF descriptor referring to an archive file, obtained by calling <b>elf_begin</b>(3) on an archive.  </dd> 
<dt><i>narsyms</i></dt> 
<dd>A pointer to a <b>size_t</b> in which the number of entries in the symbol table will be stored if this pointer is not NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>If the archive contains a symbol table, return a pointer to an array of <b>Elf_Arsym</b> structures, including the special NULL entry indicating the the end of the table. Sets <i>*narsyms</i> to the number of entries in the array (if <i>narsyms</i> is not NULL). These pointers are managed by libelf and should not be freed by the caller of <b>elf_getarsym</b>.</p>

<p>If the archive does not contain a symbol table or <i>elf</i> is not a valid archive descriptor, <b>elf_getarsym</b> returns <b>NULL.</b></p>
 <h2>SEE ALSO</h2>
<p><b>elf_begin</b>(3), <b>elf_getarhdr</b>(3), <b>elf_next</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_getarsym ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
