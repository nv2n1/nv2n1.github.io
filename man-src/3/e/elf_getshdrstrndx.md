---
title: "elf_getshdrstrndx(3)"
name: "elf_getshdrstrndx"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_getshdrstrndx/"
description: "elf_getshdrstrndx, elf_getshstrndx – retrieve the section header string table index"
---

<p>elf_getshdrstrndx, elf_getshstrndx – retrieve the section header string table index</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
int elf_getshdrstrndx("Elf *elf", size_t *dst );
int elf_getshstrndx("Elf *elf", size_t *dst ); (deprecated)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_getshdrstrndx</b>() function retrieves the section header string table index from the ELF descriptor <i>elf</i>, and stores it in the location pointed to by <i>dst</i>.</p>
<p>A section's name can be aquired with <b>elf_strptr</b>(3). This function takes the section header string table index from <b>elf_getshdrstrndx</b>() as well as the <i>sh_name</i> field from the section's <i>Elf32_Shdr</i> or <i>Elf64_Shdr</i> (see <b>elf32_getshdr</b> and <b>elf64_getshdr</b>).</p>
<p>This function handles both standard ELF values and extended section indexing. In the latter case, if the section header string table index field of the ELF header contains <b>SHN_XINDEX,</b> then the true index is stored in the <b>sh_link</b> field of section 0.</p>
<p>The function <b>elf_getshstrndx</b>() is a deprecated alias for <b>elf_getshdrstrndx</b>() and should not be used in new code (see HISTORY).</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>A pointer to an <b>Elf</b> descriptor. The descriptor must have kind <b>ELF_K_ELF .</b> If <i>elf</i> is NULL, then this function returns -1 without setting elf_errno  </dd> 
<dt><i>dst</i></dt> 
<dd>A pointer to a <b>size_t</b> location where the index of the section header string table will be stored. Must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 0 on success and stores the section header string table index in <i>dst</i>. Returns -1 on failure and sets elf_errno (if <i>elf</i> is not NULL).</p>
 <h2>SEE ALSO</h2>
<p><b>elf32_getshdr</b>(3), <b>elf64_getshdr</b>(3), <b>elf_strptr</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_getshdrstrndx (), elf_getshstrndx ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
 <h2>HISTORY</h2>
<p><b>elf_getshdrstrndx</b> first appeared in elfutils 0.142. This function was added due to elf_getshstrndx return value inconsistencies between different libelf implementations. <b>elf_getshdrstrndx</b> was introduced to ensure that 0 is returned on success.</p>
