---
title: "elf_scnshndx(3)"
name: "elf_scnshndx"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_scnshndx/"
description: "elf_scnshndx – Find the index of the SHT_SYMTAB_SHNDX section associated with a symbol table"
---

<p>elf_scnshndx – Find the index of the SHT_SYMTAB_SHNDX section associated with a symbol table</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
int elf_scnshndx(Elf_Scn *scn);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_scnshndx</b>() function searches for the <b>SHT_SYMTAB_SHNDX</b> section associated with a given symbol table section. It returns the section index of the corresponding <b>SHT_SYMTAB_SHNDX</b> section, or zero if none is found.</p>
<p>This function is used for retrieving extended section indices in ELF files with many sections, where standard symbol table entries cannot store all possible section references directly.</p>
<p>The function only returns a valid result if <i>scn</i> refers to a section of type <b>SHT_SYMTAB</b>. Otherwise, the function returns 0.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>scn</i></dt> 
<dd>An <b>Elf_Scn</b> pointer referencing a symbol table section.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the section index of the <b>SHT_SYMTAB_SHNDX</b> section if found. If no such section is found, returns 0. On error, returns -1.</p>
 <h2>SEE ALSO</h2>
<p><b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_scnshndx ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
 <h2>HISTORY</h2>
<p><b>elf_scnshndx</b> first appeared in elfutils 0.132. This function is a elfutils libelf extension and may not be available in other libelf implementations.</p>
