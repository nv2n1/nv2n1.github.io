---
title: "gelf_getnote(3)"
name: "gelf_getnote"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gelf_getnote/"
description: "gelf_getnote – Get class-independent note information at the supplied offset"
---

<p>gelf_getnote – Get class-independent note information at the supplied offset</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gelf.h&gt;
size_t gelf_getnote (Elf_Data *data, size_t offset, GElf_Nhdr *result, size_t *name_offset, size_t *desc_offset);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve the ELF note header from <i>data</i> at offset <i>offset</i> and store it in a class-independent representation pointed to by <i>result</i>. The note name and note descriptor offsets relative to the start of <i>data</i> are stored in <i>*name_offset</i> and <i>*desc_offset</i>, respectively. <b>GElf_Nhdr</b> fields <i>n_namesz</i>, <i>n_descsz</i>, and <i>n_type</i> describe the note's name length, descriptor length and type, respectively. Alignment and padding of the note data entry are handled automatically by this function. See <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5) for more information regarding ELF notes.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>data</i></dt> 
<dd>Pointer to an <b>Elf_Data</b> associated with a <b>SHT_NOTE</b> section or a <b>PT_NOTE</b> segment. <i>data-&gt;d_type</i> should be <b>ELF_T_NHDR</b> or <b>ELF_T_NHDR8</b>.  </dd> 
<dt><i>offset</i></dt> 
<dd>Offset of a note header within <i>data</i>.  </dd> 
<dt><i>result</i></dt> 
<dd>Pointer to a caller-provided <b>GElf_Nhdr</b> structure for storing the requested note header. <i>result</i> must not be NULL.  </dd> 
<dt><i>name_offset</i></dt> 
<dd>Pointer to a caller-provided <b>size_t</b> for storing the name offset of the requested note. This offset is relative to <i>data-&gt;d_buf</i>. <i>name_offset</i> must not be NULL.  </dd> 
<dt><i>desc_offset</i></dt> 
<dd>Pointer to a caller-provided <b>size_t</b> for storing the descriptor offset of the requested note. This offset is relative to <i>data-&gt;d_buf</i>. <i>desc_offset</i> must not be NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, this function updates <i>*result</i>, <i>*name_offset</i>, and <i>*desc_offset</i> and returns the offset of the next note. If there are no notes remaining then the return value will be greater than or equal to the <b>d_size</b> of <i>data</i>. On failure, this function returns zero and sets elf_errno. If <i>data</i> is NULL then zero is returned without setting elf_errno.</p>
 <h2>EXAMPLE</h2>
<pre>  size_t offset = 0;
  GElf_Nhdr nhdr;
  size_t name_offset;
  size_t desc_offset;
  while (offset &lt; data-&gt;d_size
         &amp;&amp; (offset = gelf_getnote (data, offset,
                                    &amp;nhdr, &amp;name_offset, &amp;desc_offset)) &gt; 0)
    {
      const char *name = nhdr.n_namesz == 0 ? &quot;&quot; : data-&gt;d_buf + name_offset;
      const char *desc = nhdr.n_descsz == 0 ? &quot;&quot; : data-&gt;d_buf + desc_offset;
      /* Process note here.  name and desc are not guaranteed to be
         zero-terminated.  The presence of null characters should be
         verified using n_namesz and n_descsz.  */
      [...]
    }</pre>
 <h2>SEE ALSO</h2>
<p><b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gelf_getnote ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
 <h2>HISTORY</h2>
<p><b>gelf_getnote</b> first appeared in elfutils 0.130. This function is an elfutils libelf extension and may not be available in other libelf implementations.</p>
