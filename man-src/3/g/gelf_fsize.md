---
title: "gelf_fsize(3)"
name: "gelf_fsize"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_fsize/"
description: "gelf_fsize – calculate the file size of an ELF data structure"
---

<p>gelf_fsize – calculate the file size of an ELF data structure</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
size_t gelf_fsize (Elf *elf, Elf_Type type, size_t count, unsigned int version);</code></pre><h2>DESCRIPTION</h2>
<p>Return the number of bytes needed for the on-disk representation of an array of <i>count</i> elements with type denoted by <i>type</i>. The number of bytes depends on the binary class (<b>ELFCLASS32</b> or <b>ELFCLASS64</b>) of the given <i>elf</i>. The on-disk and in-memory representations of <b>Elf_Type</b> are assumed to be the same. See <b>libelf</b>(3) for more information regarding <b>Elf_Type</b>.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>The Elf descriptor that determines the binary class used to compute the file size.  </dd> 
<dt><i>type</i></dt> 
<dd>The ELF data structure for which the file size is to be calculated.  </dd> 
<dt><i>count</i></dt> 
<dd>The number of elements of the specified type.  </dd> 
<dt><i>version</i></dt> 
<dd>The ELF version. This should be set to <b>EV_CURRENT</b>, which is the only valid value.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>The size in bytes of the specified count and type of data structure. If version is not set to <b>EV_CURRENT</b> or <i>type</i> is not a valid <b>Elf_Type</b>, then 0 is returned and elf_errno is set. Integer overflow can occur if the size of <i>type</i> multiplied by <i>count</i> is greater than <b>SIZE_MAX</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>elf32_fsize</b>(3), <b>elf64_fsize</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_fsize ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
