---
title: "elf64_fsize(3)"
name: "elf64_fsize"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf64_fsize/"
description: "elf32_fsize, elf64_fsize – calculate the file size of an ELF data structure"
---

<p>elf32_fsize, elf64_fsize – calculate the file size of an ELF data structure</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
size_t elf32_fsize(Elf_Type type, size_t count, unsigned int version);
size_t elf64_fsize(Elf_Type type, size_t count, unsigned int version);</code></pre><h2>DESCRIPTION</h2>
<p>Given an <b>Elf_Type</b> representation of a core ELF structure as well as the number of items, return the number of bytes needed for the on-disk representation in a 32-bit or 64-bit ELF file. The on-disk and in-memory representations of <b>Elf_Type</b> are assumed to be the same. See <b>libelf</b>(3) for more information regarding <b>Elf_Type</b>.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>type</i></dt> 
<dd>The ELF data structure type for which the file size is to be calculated.  </dd> 
<dt><i>count</i></dt> 
<dd>The number of elements of the specified type.  </dd> 
<dt><i>version</i></dt> 
<dd>The ELF version. This should be set to <b>EV_CURRENT</b>, which is the only valid value.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>The size in bytes of the specified count and type of data structure. If version is not set to <b>EV_CURRENT</b> or <i>type</i> is not a valid <b>Elf_Type</b>, return 0 and set a libelf error code. Integer overflow can occur if the size of <i>type</i> multiplied by <i>count</i> is greater than <b>SIZE_MAX</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_errno</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf32_fsize (), elf64_fsize ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
