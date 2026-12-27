---
title: "gelf_xlatetof(3)"
name: "gelf_xlatetof"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_xlatetof/"
description: "gelf_xlatetom – Translate class-independent ELF data from file representation to memory representation"
---

<p>gelf_xlatetom – Translate class-independent ELF data from file representation to memory representation</p>
<p>gelf_xlatetof - Translate class-independent ELF data from memory representation to file representation</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
Elf_Data gelf_xlatetom (Elf *elf, Elf_Data *dest, const Elf_Data *src, unsigned int encode);
Elf_Data gelf_xlatetof (Elf *elf, Elf_Data *dest, const Elf_Data *src, unsigned int encode);</code></pre><h2>DESCRIPTION</h2>
<p>Translate ELF data from file representation to memory representation or vice versa. File and memory representations of ELF data can differ in terms of endianness. <b>gelf_xlatetom</b>() acts as a wrapper around <b>elf32_xlatetom</b>() and <b>elf64_xlatetom</b>(). <b>gelf_xlatetof</b>() acts as a wrapper around <b>elf32_xlatetof</b>() and <b>elf64_xlatetof</b>(). The binary class (<b>ELFCLASS32</b> or <b>ELFCLASS64</b>) of <i>elf</i> is used to automatically select between the elf32 and elf64 version of each function.</p>
<p>Data in file representation normally comes from <b>elf_rawdata</b> while data in memory representation normally comes from <b>elf_getdata</b>. When there is no difference between file and memory representations, these functions simply copy the ELF data from <i>src</i> to <i>dest</i>. Otherwise the encoding will swap between <b>ELFDATA2LSB</b> (two's complement little-endian) and <b>ELFDATA2MSB</b> (two's complement big-endian). The encoding of an ELF file is specified in the <b>Elf32_Ehdr</b> or <b>Elf64_Ehdr e_ident[EI_DATA]</b> member. To know the memory encoding for a program you can <b>#include &lt;endian.h&gt;</b> and check BYTE_ORDER == LITTLE_ENDIAN (corresponding to <b>ELFDATA2LSB</b>) or BYTE_ORDER == BIG_ENDIAN (corresponding to <b>ELFDATA2MSB</b>).</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>The ELF descriptor that determines the binary class (<b>ELFCLASS32</b> or <b>ELFCLASS64</b>) used to translate between file and memory representation.  </dd> 
<dt><i>dest</i></dt> 
<dd>Destination where the translated data will be stored. The <b>d_size</b> of <i>dest</i> should be at least as big as the <b>d_size</b> of <i>src</i>.  </dd> 
<dt><i>src</i></dt> 
<dd>Source data. For the <b>xlatetom</b> functions, the source data should be in file representation. For the <b>xlatetof</b> functions, the source data should be in memory representation.  </dd> 
<dt><i>encode</i></dt> 
<dd>Specifies an encoding. Can be either <b>ELFDATA2LSB</b> (two's complement little-endian) or <b>ELFDATA2MSB</b> (two's complement big-endian). For the <b>xlatetom</b> functions, this specifies the encoding of <i>src</i>. For the <b>xlatetof</b> functions, this specifies the encoding of <i>dest</i>.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, return <i>dest</i>, which will contain the translated data. If there is no difference between the file and memory representations, <i>dest</i> will contain a copy of the source data. The <b>d_type</b> and <b>d_size</b> of <i>dest</i> will be set to those of <i>src</i>.</p>
<p>On failure, return NULL and set elf_errno. If <i>elf</i>, <i>src</i> or <i>dest</i> is NULL, then NULL is returned without setting elf_errno.</p>

 <h2>SEE ALSO</h2>
<p><b>elf32_xlatetof</b>(3), <b>elf32_xlatetom</b>(3), <b>elf64_xlatetof</b>(3), <b>elf64_xlatetom</b>(3), <b>elf_getdata</b>(3), <b>elf_rawdata</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_xlatetom () gelf_xlatetof ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
