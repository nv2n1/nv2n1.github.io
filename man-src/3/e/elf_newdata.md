---
title: "elf_newdata(3)"
name: "elf_newdata"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_newdata/"
description: "elf_newdata – Add a new Elf_Data descriptor to a section"
---

<p>elf_newdata – Add a new Elf_Data descriptor to a section</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf_Data * elf_newdata(Elf_Scn *scn);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_newdata</b>() function creates a new <b>Elf_Data</b> descriptor and associates it with the section referred to by <i>scn .</i> This descriptor can be used to describe new section contents for an ELF object being constructed or modified.</p>
<p>The section must not be the null section (index 0). If the section has no data associated with it yet, or was created using <b>elf_newscn</b>(), this function creates the first <b>Elf_Data</b> descriptor for the section.</p>
<p>Subsequent calls to <b>elf_newdata</b>() will append new data descriptors to the section.</p>
<p>The returned descriptor is marked dirty so that it will be included during <b>elf_update</b>()<b>.</b> The returned descriptor is also initialized to represent no data with <i>d_buf</i> set to NULL, <i>d_type</i> set to <b>ELF_T_BYTE</b>, <i>d_version</i> set to <b>EV_CURRENT</b>, <i>d_size</i>, <i>d_off</i>, set to zero, and <i>d_align</i> set to one.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>scn</i></dt> 
<dd>A section descriptor to which the new data descriptor should be attached. Must not be section zero, the null section. If <i>scn</i> is NULL this function returns NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, a pointer to a new, writable <b>Elf_Data</b> descriptor is returned. On failure, NULL is returned an elf_errno is set. If <i>scn</i> is NULL, then NULL is returned and elf_errno is not set.</p>
<p>The caller is responsible for configuring the return value (see DESCRIPTION for default field values).</p>
 <h2>SEE ALSO</h2>
<p><b>elf_getdata</b>(3), <b>elf_newscn</b>(3), <b>elf_update</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_newdata ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
