---
title: "elf32_xlatetof(3)"
name: "elf32_xlatetof"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf32_xlatetof/"
description: "elf32_xlatetof – Translate ELF data from file representation to memory representation or vice versa."
---

<pre>elf32_xlatetom, elf64_xlatetom - translate 32-bit or 64-bit ELF data from file
representation to memory representation
elf32_xlatetof, elf64_xlatetof - translate 32-bit or 64-bit ELF data from memory
representation to file representation
</pre> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
int elf32_xlatetom(Elf_Data *dst, const Elf_Data *src, unsigned int encoding);
int elf64_xlatetom(Elf_Data *dst, const Elf_Data *src, unsigned int encoding);
int elf32_xlatetof(Elf_Data *dst, const Elf_Data *src, unsigned int encoding);
int elf64_xlatetof(Elf_Data *dst, const Elf_Data *src, unsigned int encoding);</code></pre><h2>DESCRIPTION</h2>
<p>Translate ELF data from file representation to memory representation or vice versa. File and memory representations of ELF data can differ in terms of endianness. Data in file representation normally comes from <b>elf_rawdata</b> while data in memory representation normally comes from <b>elf_getdata</b>. When there is no difference between file and memory representations, these functions simply copy the ELF data from <i>src</i> to <i>dst</i>. Otherwise the encoding will swap between <b>ELFDATA2LSB</b> (two's complement little-endian) and <b>ELFDATA2MSB</b> (two's complement big-endian). The encoding of an ELF file is specified in the <b>Elf32_Ehdr</b> or <b>Elf64_Ehdr e_ident[EI_DATA]</b> member. To know the memory encoding for a program you can <b>#include &lt;endian.h&gt;</b> and check BYTE_ORDER == LITTLE_ENDIAN (corresponding to <b>ELFDATA2LSB</b>) or BYTE_ORDER == BIG_ENDIAN (corresponding to <b>ELFDATA2MSB</b>).</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>dst</i></dt> 
<dd>Destination where the translated data will be stored. The <b>d_size</b> of <i>dst</i> should be at least as big as the <b>d_size</b> of <i>src</i>.  </dd> 
<dt><i>src</i></dt> 
<dd>Source data. For the <b>xlatetom</b> functions, the source data should be in file representation. For the <b>xlatetof</b> functions, the source data should be in memory representation.  </dd> 
<dt><i>encoding</i></dt> 
<dd>Specifies an encoding. Can be either <b>ELFDATA2LSB</b> (two's complement little-endian) or <b>ELFDATA2MSB</b> (two's complement big-endian). For the <b>xlatetom</b> functions, this specifies the encoding of <i>src</i>. For the <b>xlatetof</b> functions, this specifies the encoding of <i>dst</i>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, return <i>dst</i>, which will contain the translated data. If there is no difference between the file and memory representations, <i>dst</i> will contain a copy of the source data. The <b>d_type</b> and <b>d_size</b> of <i>dst</i> will be set to those of <i>src</i>.</p>
<p> <br/> If an error occurs, return NULL and set a libelf error code.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_errno</b>(3), <b>elf_getdata</b>(3), <b>elf_rawdata</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf32_xlatetom (), elf64_xlatetom (), elf32_xlatetof (), elf64_xlatetof ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
