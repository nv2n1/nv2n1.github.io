---
title: "elf_cntl(3)"
name: "elf_cntl"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_cntl/"
description: "elf_cntl – perform control operations on an ELF descriptor"
---

<p>elf_cntl – perform control operations on an ELF descriptor</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
int elf_cntl(Elf *elf, Elf_Cmd cmd);</code></pre><h2>DESCRIPTION</h2>
<p>Perform control operations on the ELF descriptor <i>elf</i> according to the operation specified by <i>cmd</i>.</p>
<p>The following commands are supported:</p>

<dl> 
<dt><b>ELF_C_FDDONE</b></dt> 
<dd>This command tells <b>libelf</b> that the application is done using the file descriptor associated with the <i>elf</i> object. The file descriptor may then be closed immediately without affecting the in-memory ELF data. Unless all data has been read from the file descriptor (see <b>ELF_C_FDREAD</b> below) future operation on the Elf descriptor may fail.  </dd> 
<dt><b>ELF_C_FDREAD</b></dt> 
<dd>This command causes <b>libelf</b> to read the entire contents of the underlying file into memory immediately. <b>libelf</b> generally reads and parses elements of ELF files only when they are required. This command instead triggers <b>libelf</b> to read all elements immediately. Using this command ensures that <b>ELF_C_FDDONE</b> may be used without causing future operations on the Elf descriptor to fail.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, returns 0.</p>
<p>On failure, it returns -1 and sets an error that can be retrieved with <b>elf_errmsg</b>(3).</p>

 <h2>SEE ALSO</h2>
<p><b>libelf</b>(3), <b>elf_errmsg</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface Attribute Value</b></td> </tr> <tr> <td>elf_cntl () Thread safety MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
