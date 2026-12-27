---
title: "elf_rawdata(3)"
name: "elf_rawdata"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_rawdata/"
description: "elf_rawdata – Retrieve unprocessed section data from an ELF section."
---

<p>elf_rawdata – Retrieve unprocessed section data from an ELF section.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf_Data *elf_rawdata(Elf_Scn *scn, Elf_Data *data);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_rawdata</b>() function returns a pointer to an <b>Elf_Data</b> structure containing the unprocessed (raw) contents of the section identified by <i>scn</i>. This raw view reflects the exact on-disk binary layout of the ELF file with no modifications made for endianness or memory alignment. Use <b>elf_getdata</b>(3) to acquire a view of the data that has been translated to the in-memory format.</p>
<p>If <i>data</i> is NULL, the raw data of the section is returned. If <i>data</i> is not NULL and raw data has not been initialized, the call fails.</p>
<p>For compressed sections (i.e., with the <b>SHF_COMPRESSED</b> flag), the returned <b>Elf_Data</b> contains the compressed form, and its <b>d_type</b> is <b>ELF_T_CHDR</b>.</p>
<p>For sections of type <b>SHT_NOBITS ,</b> the <b>d_buf</b> pointer is NULL.</p>
<p>The <i>Elf_Data *</i> returned by this function and it's <i>d_buf</i> are owned by libelf and should not be freed. They are only valid until <b>elf_end</b>(3) is called on the <i>Elf</i> descriptor associated with <i>scn</i>.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>scn</i></dt> 
<dd>A section descriptor returned from <b>elf_getscn</b>(3) or <b>elf_nextscn</b>(3)<b>.</b> If NULL, then this function returns NULL.  </dd> 
<dt><i>data</i></dt> 
<dd>Must be NULL on initial invocation. Any other use is not supported.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to an <b>Elf_Data</b> descriptor describing the raw contents of the section. On failure, NULL is returned and elf_errno is set.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_getdata</b>(3), <b>elf_getscn</b>(3), <b>elf_compress</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_rawdata ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
