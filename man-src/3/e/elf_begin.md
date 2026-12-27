---
title: "elf_begin(3)"
name: "elf_begin"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_begin/"
description: "elf_begin – initialize an ELF descriptor"
---

<p>elf_begin – initialize an ELF descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
Elf *elf_begin(int fildes, Elf_Cmd cmd, Elf *ref);</code></pre><h2>DESCRIPTION</h2>
<p>Initialize and return a handle to an ELF file for use with the elfutils <b>libelf</b> library and related elfutils libraries such as <b>libdw</b>.</p>
<p>The returned <b>Elf</b> descriptor must be released using <b>elf_end(3)</b>.</p>
<p><b>elf_version(3)</b> must be called before using any <b>libelf</b> library including <b>elf_begin(3)</b>.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>fildes</i></dt> 
<dd>A file descriptor referring to an ELF object. The descriptor should be open for reading, and optionally for writing, depending on the intended operation. If <i>ref</i> is non-NULL, then <i>fildes</i> must either be -1 or be set to the same file descriptor as the one associated with <i>ref</i>.</dd> 
<dt><i>cmd</i></dt> 
<dd>Specifies the action to perform. Common values include:</dd>
</dl> <dl> 
<dt><b>ELF_C_NULL</b></dt> 
<dd>Return a NULL pointer instead of initializing an ELF descriptor. Ignores <i>ref</i>.</dd> 
<dt><b>ELF_C_READ</b></dt> 
<dd>Open an ELF descriptor for reading.</dd> 
<dt><b>ELF_C_WRITE</b></dt> 
<dd>Open an ELF descriptor for writing. The descriptor initially refers to an empty file.</dd> 
<dt><b>ELF_C_RDWR</b></dt> 
<dd>Open an ELF descriptor for reading and writing.</dd> 
<dt><b>ELF_C_READ_MMAP</b></dt> 
<dd>Open an ELF descriptor for reading using mmap, if available. The <b>ELF_C_*_MMAP</b> commands are an elfutils libelf extension and may not be available in other libelf implementations. Once the mmap size is set attempts to extend the size may fail. Therefore, <b>ELF_C_*_MMAP</b> commands tend to be more useful for in-place modifications or removal of data from an ELF descriptor.</dd> 
<dt><b>ELF_C_WRITE_MMAP</b></dt> 
<dd>Open an ELF descriptor for writing using mmap, if available. The descriptor initially refers to an empty file.</dd> 
<dt><b>ELF_C_RDWR_MMAP</b></dt> 
<dd>Open an ELF descriptor for reading and writing using mmap, if available.</dd> 
<dt><b>ELF_C_READ_MMAP_PRIVATE</b></dt> 
<dd>Open an ELF descriptor for reading using mmap, if available. This command invokes mmap with MAP_PRIVATE whereas the other <b>ELF_C_*_MMAP</b> commands invoke mmap with MAP_SHARED. See <b><a href="/docs/linux/man/2-mmap/">mmap</a>(2)</b> for more information.</dd>
</dl> <dl> 
<dt><i>ref</i></dt> 
<dd>A reference to an existing Elf descriptor. If <i>ref</i> refers to regular ELF binary (not an AR file), then <b>elf_begin</b> will duplicate <i>ref</i>. The reference count associated with <i>ref</i> will be incremented and <b>elf_end(3)</b> will need to be called an additional time to deallocate <i>ref</i>. <i>ref</i> must have been opened with read/write permissions consistent with <i>cmd</i>. <p>If <i>ref</i> refers to an AR file, then the ELF descriptor returned will be the first available object member of the archive (see <b>elf_next(3)</b> for more information).</p> <p><i>ref</i> may be NULL, in which case this argument is ignored.</p>  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>elf_begin()</b> returns a pointer to a new Elf descriptor. If <i>cmd</i> is <b>ELF_C_NULL</b> then NULL is returned. If <i>ref</i> is non-NULL and isn't an AR file, then a copy of <i>ref</i> is returned. On failure, <b>elf_begin()</b> returns NULL and sets an internal error state that can be retrieved with <b>elf_errmsg(3)</b>.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b>elf_clone</b>(3), <b>elf_end</b>(3), <b>elf_next</b>(3), <b>elf_rand</b>(3), <b>libelf</b>(3), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p>
 <h2>ATTRIBUTES</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>elf_begin ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
