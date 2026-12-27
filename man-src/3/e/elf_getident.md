---
title: "elf_getident(3)"
name: "elf_getident"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_getident/"
description: "elf_getident – return the ELF identification bytes"
---

<p>elf_getident – return the ELF identification bytes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
char * elf_getident("Elf *elf", size_t *nbytes );</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_getident</b>() function returns a pointer to the 16-byte ELF identification array from the ELF header of the given descriptor <i>elf</i>.</p>
<p>This identification data begins with the magic number `<b>\177ELF</b>` and includes the class, data encoding, ELF version, OS ABI, and ABI version fields. It corresponds to the first <b>EI_NIDENT</b> bytes of the ELF header and can be accessed via the <b>e_ident</b> field of either <b>Elf32_Ehdr</b> or <b>Elf64_Ehdr .</b></p>
<p>If <i>elf</i> is a valid descriptor for an ELF object, the function returns a pointer to the internal buffer containing the header's identification bytes. The buffer is owned by the library and must not be modified or freed by the caller.</p>
<p>If <i>nbytes</i> is not NULL, the function sets to <b>EI_NIDENT</b> (16), the length in bytes of the returned identifier.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>Pointer to an <b>Elf</b> descriptor referring to a valid ELF object. If the descriptor does not represent an ELF object file (is NULL or <b>elf_kind</b>() is not <b>ELF_K_ELF</b> ), NULL is returned.  </dd> 
<dt><i>nbytes</i></dt> 
<dd>Optional pointer to a <b>size_t</b> variable. If non-NULL, it will be set to the length of the returned buffer (always EI_NIDENT on success, 0 on failure).  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the internal 16-byte <b>e_ident</b> buffer on success and NULL on failure. Does not set elf_errno.</p>
<p>This buffer is indexed using the <b>EI_CLASS</b>, <b>EI_DATA</b>, <b>EI_VERSION</b>, <b>EI_OSABI</b>, and <b>EI_ABIVERSION</b> macros found in elf.h. Also see <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5).</p>
 <h2>SEE ALSO</h2>
<p><b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_getident ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
