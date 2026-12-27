---
title: "elf_getdata_rawchunk(3)"
name: "elf_getdata_rawchunk"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_getdata_rawchunk/"
description: "elf_getdata_rawchunk – create a raw data descriptor from a file offset"
---

<p>elf_getdata_rawchunk – create a raw data descriptor from a file offset</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf_Data * elf_getdata_rawchunk("Elf *elf", int64_t offset , size_t size , Elf_Type type );</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_getdata_rawchunk</b>() function returns an <b>Elf_Data</b> descriptor that refers to a raw region of the ELF file, starting at the given file <i>offset</i> and spanning <i>size</i> bytes. This is used to access arbitrary byte ranges in the ELF file that may not correspond to any section or segment.</p>
<p>The returned <b>Elf_Data</b> <i>d_buf</i> will be properly aligned for the requested <i>type</i>.</p>
<p>If the file’s byte order matches the host, and alignment permits, the raw data is returned as-is. If the file’s byte order differs, the buffer is converted into native byte order and aligned for direct access. This behaves like <b>elf_getdata</b>(), and not <b>elf_rawdata</b>(). The contents of the return value's <i>d_buf</i> are a decoded representation.</p>
<p>The returned data is not associated with any section or update mechanism. It will not be included in any output written by <b>elf_update</b>(3). It is also owned by libelf and is valid until <b>elf_end</b>() is called on <i>elf</i>.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>A pointer to an <b>Elf</b> descriptor representing the ELF file.  </dd> 
<dt><i>offset</i></dt> 
<dd>The starting file offset in bytes. This must lie within the bounds of the file.  </dd> 
<dt><i>size</i></dt> 
<dd>The number of bytes to include in the data chunk, starting at <i>offset</i>.  </dd> 
<dt><i>type</i></dt> 
<dd>An <b>Elf_Type</b> enumeration value indicating the intended interpretation of the data. Values include:  </dd>
</dl> <dl> 
<dt><b>ELF_T_BYTE</b></dt> 
<dd>Raw bytes.</dd> 
<dt><b>ELF_T_ADDR, ELF_T_OFF, ELF_T_HALF, ELF_T_WORD, ELF_T_XWORD, ELF_T_SWORD, ELF_T_SXWORD</b></dt> 
<dd>Integer and pointer types.</dd> 
<dt><b>ELF_T_EHDR, ELF_T_SHDR, ELF_T_PHDR</b></dt> 
<dd>ELF file, section, and program headers.</dd> 
<dt><b>ELF_T_SYM, ELF_T_DYN, ELF_T_REL, ELF_T_RELA, ELF_T_RELR</b></dt> 
<dd>Symbols and relocations.</dd> 
<dt><b>ELF_T_NHDR, ELF_T_CHDR, ELF_T_NHDR8</b></dt> 
<dd>ELF note headers and compressed data headers.</dd> 
<dt><b>ELF_T_VDEF, ELF_T_VDAUX, ELF_T_VNEED, ELF_T_VNAUX</b></dt> 
<dd>Versioning structures.</dd> 
<dt><b>ELF_T_SYMINFO, ELF_T_MOVE, ELF_T_LIB</b></dt> 
<dd>Other ELF metadata.</dd> 
<dt><b>ELF_T_GNUHASH</b></dt> 
<dd>GNU-style hash table.</dd> 
<dt><b>ELF_T_AUXV</b></dt> 
<dd>Auxiliary vectors.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns a pointer to an <b>Elf_Data</b> descriptor on success.</p>
<p>Returns NULL if any arguments are invalid, or if memory allocation or file reading fails. An error code is set which can be retrieved with <b>elf_errmsg</b>(). The result is cached and shared between repeated calls using the same arguments.</p>
 <h2>SEE ALSO</h2>
<p><b>elf</b>(3), <b>elf_errmsg</b>(3), <b>elf_getdata</b>(3), <b>elf_getscn</b>(3), <b>elf_rawdata</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_getdata_rawchunk ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
 <h2>HISTORY</h2>
<p><b>elf_getdata_rawchunk</b> first appeared in elfutils 0.130. This function is a elfutils libelf extension and may not be available in other libelf implementations.</p>
