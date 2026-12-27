---
title: "elf_getarhdr(3)"
name: "elf_getarhdr"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_getarhdr/"
description: "elf_getarhdr – retrieve archive member header information"
---

<p>elf_getarhdr – retrieve archive member header information</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf_Arhdr *elf_getarhdr(Elf *elf);</code></pre><h2>DESCRIPTION</h2>
<p>Return a <b>Elf_Arhdr *</b> describing the archive header of the archive member currently referred to by an ELF descriptor.</p>
<p>The <b>Elf_Arhdr</b> structure is defined as:</p>

<pre>typedef struct {
  char *ar_name;                /* Name of archive member.  */
  time_t ar_date;               /* File date.  */
  uid_t ar_uid;                 /* User ID.  */
  gid_t ar_gid;                 /* Group ID.  */
  mode_t ar_mode;               /* File mode.  */
  int64_t ar_size;              /* File size.  */
  char *ar_rawname;             /* Original name of archive member.  */
} Elf_Arhdr;</pre>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>elf</i></dt> 
<dd>An ELF descriptor referring to a member of an archive file.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>If <i>elf</i> refers to an archive member, <b>elf_getarhdr()</b> returns a pointer to its archive header. This pointer is valid until <i>elf</i> or the parent archive Elf descriptor are closed using <b>elf_end()</b>. If <i>elf</i> does not refer to an archive member or the header cannot be acquired then NULL is returned.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_begin</b>(3), <b>elf_getaroff</b>(3), <b>elf_next</b>(3), <b>elf_rand</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_getarhdr ()</td> <td>Thread safety</td> <td>MT-safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
