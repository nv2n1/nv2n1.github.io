---
title: "elf_flagphdr(3)"
name: "elf_flagphdr"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_flagphdr/"
description: "elf_flagelf, elf_flagdata, elf_flagehdr, elf_flagphdr, elf_flagscn, elf_flagshdr – set or clear flags on ELF descriptors and components"
---

<p>elf_flagelf, elf_flagdata, elf_flagehdr, elf_flagphdr, elf_flagscn, elf_flagshdr – set or clear flags on ELF descriptors and components</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
unsigned int elf_flagelf(Elf * elf, Elf_Cmd cmd, unsigned int flags);
unsigned int elf_flagehdr(Elf * elf, Elf_Cmd cmd, unsigned int flags);
unsigned int elf_flagphdr(Elf * elf, Elf_Cmd cmd, unsigned int flags);
unsigned int elf_flagscn(Elf_Scn * scn, Elf_Cmd cmd, unsigned int flags);
unsigned int elf_flagshdr(Elf_Scn * scn, Elf_Cmd cmd, unsigned int flags);
unsigned int elf_flagdata(Elf_Data * data, Elf_Cmd cmd, unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>These functions allow the caller to set or clear flags on various ELF components managed by <b>libelf .</b> They are typically used to indicate that a component has been modified (dirty), or to control layout behavior during output.</p>
<p><b>elf_flagelf</b>() modifies flags on the top-level <b>Elf</b> descriptor.</p>
<p><b>elf_flagdata</b>() modifies flags on an <b>Elf_Data</b> descriptor, typically retrieved using <b>elf_getdata</b>(3) or created with <b>elf_newdata</b>(3).</p>
<p><b>elf_flagehdr</b>() modifies flags on the ELF header for a ELF descriptor (e.g., the result of <b>gelf_getehdr</b>(3)).</p>
<p><b>elf_flagphdr</b>() modifies flags on the program header table of an ELF descriptor.</p>
<p><b>elf_flagscn</b>() modifies flags on an <b>Elf_Scn</b> (section) descriptor.</p>
<p><b>elf_flagshdr</b>() modifies flags on the section header of a given <b>Elf_Scn .</b></p>
<p>The <i>cmd</i> argument determines whether the given flags should be set ( <b>ELF_C_SET</b> ) or cleared ( <b>ELF_C_CLR</b> ).</p>
<p>The following flag values may be passed via the <i>flags</i> parameter:</p>

<dl> 
<dt><b>ELF_F_DIRTY</b></dt> 
<dd>Marks the object as modified. This ensures changes to the component is written out during <b>elf_update</b>(3).  </dd> 
<dt><b>ELF_F_LAYOUT</b></dt> 
<dd>Indicates that the layout of the ELF component is managed manually. Offsets and sizes will be preserved as provided. This flag is only used with <b>elf_flagelf</b>() and is ignored when used with other functions. If this flag is set the user must set Ehdr <i>e_phoff</i>, <i>e_shoff</i>, as well as <b>Elf_Data</b> <i>d_off</i> and Shdr <i>sh_offset</i>. If not set, then these offsets will be recalculated when <b>elf_update</b> is called. If <b>ELF_F_LAYOUT</b> is set then changes to phdr offsets will prevent elf_update from automatically adjusting shdr offsets.  </dd> 
<dt><b>ELF_F_PERMISSIVE</b></dt> 
<dd>Enables relaxed validation of object structure. This flag permits nonstandard layouts without strict checks. Specifically this removes a check in <b>elf_update</b>() that the section <i>sh_size</i> is a multiple of the section <i>sh_entsize</i> (if not zero). This flag is only used with <b>elf_flagelf</b>() and is ignored when used with other functions. <b>ELF_F_PERMISSIVE</b> is an elfutils libelf extention and may not be available in other libelf implementations.  </dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt><i>obj</i></dt> 
<dd>The object to be modified: For <b>elf_flagelf</b>, <b>elf_flagehdr</b>, <b>elf_flagphdr</b>, this is an <b>Elf *</b> descriptor. For <b>elf_flagscn</b> and <b>elf_flagshdr ,</b> this is an <b>Elf_Scn *</b> descriptor. For <b>elf_flagdata ,</b> an <b>Elf_Data *</b> buffer.  </dd> 
<dt><i>cmd</i></dt> 
<dd>Must be either: <b>ELF_C_SET</b> to set the given flags, or <b>ELF_C_CLR</b> to clear them.  </dd> 
<dt><i>flags</i></dt> 
<dd>Bitmask of flags to modify. May include any combination of <b>ELF_F_DIRTY ,</b> <b>ELF_F_LAYOUT ,</b> and <b>ELF_F_PERMISSIVE .</b> <p>Note that <b>ELF_F_LAYOUT</b> and <b>ELF_F_PERMISSIVE</b> are only used with <b>elf_flagelf</b>() and are ignored for other functions.</p>  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the new value of the flags after the set/clear operation.</p>
<p>Returns 0 on error, and sets an error code retrievable via <b>elf_errmsg</b>(3). If the first argument is NULL then 0 is return and no error code is set.</p>
<p>If the last flag is cleared, 0 will be returned as the new flag value. In this case 0 is not an error indicator and no error code is set.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_errmsg</b>(3), <b>elf_update</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_flagelf (), elf_flagehdr(), elf_flagphdr(), elf_flagscn(), elf_flagshdr(), elf_flagdata()</td> <td>Thread safety</td> <td>MT-Unsafe race</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
