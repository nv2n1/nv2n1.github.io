---
title: "libelf(3)"
name: "libelf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libelf/"
description: "libelf – a library for accessing and manipulating ELF (Executable and Linkable Format) files"
---

<p>libelf – a library for accessing and manipulating ELF (Executable and Linkable Format) files</p> <h2>LIBRARY</h2>
<p>Elfutils library (<b>libelf</b>, <b>libelf.so</b>, <b>-lelf</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
#include &lt;gelf.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libelf</b> library provides an API for reading, writing, and manipulating ELF (Executable and Linkable Format) files. ELF is a standard format for object files, shared libraries, core dumps, and executables. See <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5) for more information regarding ELF.</p>
<p><b>libelf</b> provides routines for working with ELF object file headers, sections, symbol tables, relocation entries, and other key components.</p>
<p>The core of the library is based on <i>Elf</i> file descriptors representing ELF files, which can be read from, written to, or updated in-place. The <b>elf_begin</b> function initializes access to an ELF object, while additional functions like <b>elf_getscn</b>, <b>elf_getdata</b>, and <b>elf_ndxscn</b> provide access to specific parts of the ELF file.</p>
 <h2>GELF INTERFACE</h2>
<p><b>&lt;gelf.h&gt;</b> provides a class-independent interface to <b>libelf</b> that transparently handles both <b>ELFCLASS32</b> and <b>ELFCLASS64</b> binaries. This allows callers to avoid selecting <b>libelf</b> functions that are specialized for working with a particular class of ELF binary.</p>
<p><i>GElf_</i> types defined in <b>&lt;gelf.h&gt;</b> are aliases for their <i>Elf64_</i> equivalents. Any conversions to <i>Elf32_</i> types are handled internally by <b>gelf_</b> functions. See <b>GELF DATA STRUCTURES</b> and <b>GELF MACROS</b> for more information. When using <b>gelf_</b> functions that modify data structure values for <b>ELFCLASS32</b> binaries, the size of the value should not exceed the maximum size of the <b>ELFCLASS32</b> equivalent.</p>
 <h2>FILE VS MEMORY REPRESENTATION</h2>
<p>The <b>libelf</b> library distinguishes between the file representation of an ELF file and its memory representation.</p>

<p>File Representation refers to the format in which an ELF file is stored on disk. The fields in the file may use specific sizes, alignment, and byte ordering (endianness) that could be different from the native format used by the host system.</p>

<p>Memory Representation refers to the way the ELF data is organized when loaded into an application's memory. In memory, the data structures are typically converted into the native format of the host system (e.g., the system's endianness, word size, and alignment).</p>

<p><b>libelf</b> provides the following functions to translate ELF data between file and memory representations: <b>elf32_xlatetom</b>, <b>elf64_xlatetom</b>, <b>elf32_xlatetof</b>, and <b>elf64_xlatetof</b>. <b>&lt;gelf.h&gt;</b> provides <b>gelf_xlatetom</b> and <b>gelf_xlatetof</b> for class-independent translation between file and memory representations.</p>
<p>See <b>elf32_xlatetom</b>(3) for more information.</p>
 <h2>ELF VERSION</h2>
<p>To account for the possibility of multiple versions of the ELF specification, the ELF version number must be specified with the <b>elf_version</b> function before any other <b>libelf</b> functions. This function sets <b>libelf</b>'s ELF version to the specified value. At this time the only supported ELF version is <b>EV_CURRENT</b>.</p>
 <h2>DESCRIPTORS</h2>
<p><i>Elf</i> descriptors the central <b>libelf</b> object for accessing and manipulating ELF files. They are created with the <b>elf_begin</b>, <b>elf_clone</b>, and <b>elf_memory</b> functions and closed with the <b>elf_end</b> function.</p>
<p><b>libelf</b> also provides <i>Elf_Scn</i> and <i>Elf_Data</i> descriptors for ELF sections and section contents, respectively. Members of the <i>Elf_Data</i> struct are described below. Members of the <i>Elf</i> and <i>Elf_Scn</i> structs are hidden from applications.</p>
<p>These descriptors can be acquired and modified using various functions provided by <b>libelf</b>. See <b>libelf.h</b> for a complete list.</p>
 <h2>ERROR HANDLING</h2>
<p>If a <b>libelf</b> function encounters an error it will set an internal error code that can be retrieved with <b>elf_errno</b>. Each thread maintains its own separate error code. The meaning of each error code can be determined with <b>elf_errmsg,</b> which returns a string describing the error. <b>libelf</b> functions returning a pointer return NULL on failure.</p>
 <h2>MEMORY MANAGEMENT</h2>
<p><b>libelf</b> manages all of the memory it allocates and frees it with <b>elf_end</b>. The application must not call <b>free</b> on any memory allocated by <b>libelf</b>.</p>
 <h2>NAMESPACE</h2>
<p><b>libelf</b> uses the following prefix format. See <b>libelf.h</b> and <b>gelf.h</b> for more information.</p>
 <dl> 
<dt><b>elf_</b></dt> 
<dd>Functions usable with both 32-bit and 64-bit ELF files.  </dd> 
<dt><b>elf32_</b></dt> 
<dd>Functions usable with 32-bit ELF files.  </dd> 
<dt><b>elf64_</b></dt> 
<dd>Functions usable with 64-bit ELF files.  </dd> 
<dt><b>Elf_</b></dt> 
<dd>Type that represents data for both 32-bit and 64-bit ELF files.  </dd> 
<dt><b>Elf32_</b></dt> 
<dd>Type that represents data for 32-bit ELF files.  </dd> 
<dt><b>Elf64_</b></dt> 
<dd>Type that represents data for 64-bit ELF files.  </dd> 
<dt><b>ELF_C_</b></dt> 
<dd><i>Elf_Cmd</i> values used in functions such as <b>elf_flagset</b> and <b>elf_cntl</b>.  </dd> 
<dt><b>ELF_F_</b></dt> 
<dd>Flags for ELF structures.  </dd> 
<dt><b>ELF_K_</b></dt> 
<dd><i>Elf_Kind</i> Identification values for recognized object file types.  </dd> 
<dt><b>ELF_T_</b></dt> 
<dd><i>Elf_Type</i> values representing the known types of ELF data such as <b>ELF_T_BYTE</b>, (unsigned char) <b>ELF_T_REL</b>, (relocation entry) or <b>ELF_T_SYM</b> (symbol record).  </dd> 
<dt><b>gelf_</b></dt> 
<dd>Class-independent functions.  </dd> 
<dt><b>GElf_</b></dt> 
<dd>Class-independent types.  </dd> 
<dt><b>GELF_</b></dt> 
<dd>Class-independent macros.</dd>
</dl>  <h2>DATA STRUCTURES</h2>
<p><b>libelf</b> implements the following data structures, in addition to including the data structures given in the ELF specification (see <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5) for more information).</p>
 <h3>Section Compression Header</h3>
<pre>typedef struct {
   Elf32_Word   ch_type;
   Elf32_Word   ch_size;
   Elf32_Word   ch_addralign;
} Elf32_Chdr;
typedef struct {
   Elf64_Word   ch_type;
   Elf64_Word   ch_reserved;
   Elf64_Xword  ch_size;
   Elf64_Xword  ch_addralign;
 } Elf64_Chdr;</pre>

<dl> 
<dt><i>ch_type</i></dt> 
<dd>Compression format type. Legal values include <b>ELFCOMPRESS_ZLIB</b>, <b>ELFCOMPRESS_ZSTD</b>, the inclusive range between <b>ELFCOMPRESS_LOOS</b> to <b>ELFCOMPRESS_HIOS</b> as well as the inclusive range between <b>ELFCOMPRESS_LOPROC</b> and <b>ELFCOMPRESS_HIPROC</b>  </dd>
</dl> <dl> 
<dt><b>ELFCOMPRESS_ZLIB</b></dt> 
<dd>ZLIB/DEFLATE algorithm.</dd> 
<dt><b>ELFCOMPRESS_ZSTD</b></dt> 
<dd>Zstandard algorithm.</dd> 
<dt><b>ELFCOMPRESS_LOOS</b></dt> 
<dd>Start of OS-specific compression types.</dd> 
<dt><b>ELFCOMPRESS_HIOS</b></dt> 
<dd>End of OS-specific compression types.</dd> 
<dt><b>ELFCOMPRESS_LOPROC</b></dt> 
<dd>Start of processor-specific compression types.</dd> 
<dt><b>ELFCOMPRESS_HIPROC</b></dt> 
<dd>End of processor-specific compression types.</dd>
</dl> 
<dl> 
<dt><i>ch_reserved</i></dt> 
<dd>Space reserved for use by <b>libelf</b>.  </dd> 
<dt><i>ch_size</i></dt> 
<dd>Data size of uncompressed section.  </dd> 
<dt><i>ch_addralign</i></dt> 
<dd>Alignment of uncompressed section.   </dd>
</dl> <h3>Section Data</h3>
<pre>typedef struct {
  void *d_buf;
  Elf_Type d_type;
  unsigned int d_version;
  size_t d_size;
  int64_t d_off;
  size_t d_align;
} Elf_Data;</pre>

<dl> 
<dt><i>d_buf</i></dt> 
<dd>Pointer to the actual data. Use <b>elf_getdata</b> to retrieve data in memory representation and <b>elf_rawdata</b> to retrieve data in file representation.  </dd> 
<dt><i>d_type</i></dt> 
<dd>The <i>Elf_Type</i> of this piece of data. See the <i>Elf_Type</i> enum in <b>libelf.h</b> for descriptions of each value.  </dd> 
<dt><i>d_version</i></dt> 
<dd>The ELF version for this data.  </dd> 
<dt><i>d_size</i></dt> 
<dd>The size in bytes of this data.  </dd> 
<dt><i>d_off</i></dt> 
<dd>The section offset of this data.  </dd> 
<dt><i>d_align</i></dt> 
<dd>The section alignment of this data.  </dd>
</dl> <h3>Archive Member Header</h3>
<pre>typedef struct {
  char *ar_name;
  time_t ar_date;
  uid_t ar_uid;
  gid_t ar_gid;
  mode_t ar_mode;
  int64_t ar_size;
  char *ar_rawname;
} Elf_Arhdr;</pre>

<dl> 
<dt><i>ar_name</i></dt> 
<dd>Name of archive member.  </dd> 
<dt><i>ar_data</i></dt> 
<dd>File date.  </dd> 
<dt><i>ar_uid</i></dt> 
<dd>User ID.  </dd> 
<dt><i>ar_gid</i></dt> 
<dd>Group ID.  </dd> 
<dt><i>ar_mode</i></dt> 
<dd>File mode.  </dd> 
<dt><i>ar_size</i></dt> 
<dd>File size.  </dd> 
<dt><i>ar_rawname</i></dt> 
<dd>Original name of archive member.  </dd>
</dl> <h3>Archive Symbol Table Entry</h3>
<pre>typedef struct {
  char *as_name;
  size_t as_off;
  unsigned long int as_hash;
} Elf_Arsym;</pre>

<dl> 
<dt><i>as_name</i></dt> 
<dd>Symbol name.  </dd> 
<dt><i>as_off</i></dt> 
<dd>Offset for this file in the archive.  </dd> 
<dt><i>as_hash</i></dt> 
<dd>Hash value of the name.  </dd>
</dl> <h2>GELF DATA STRUCTURES</h2>
<p><i>GElf_</i> types are aliases for their <i>Elf64_</i> equivalents. See <b><a href="/docs/linux/man/5-elf/">elf</a>(5)</b> for more information regarding the underlying types.</p>

<table> <tr style="border-bottom-style: solid;"> <td><b>GElf type</b></td> <td><b>Underlying 64-bit type</b></td> </tr> <tr> <td>GElf_Half</td> <td>Elf64_Half</td> </tr> <tr> <td>GElf_Word</td> <td>Elf64_Word</td> </tr> <tr> <td>GElf_Sword</td> <td>Elf64_Sword</td> </tr> <tr> <td>GElf_Xword</td> <td>Elf64_Xword</td> </tr> <tr> <td>GElf_Sxword</td> <td>Elf64_Sxword</td> </tr> <tr> <td>GElf_Addr</td> <td>Elf64_Addr</td> </tr> <tr> <td>GElf_Off</td> <td>Elf64_Off</td> </tr> <tr> <td>GElf_Ehdr</td> <td>Elf64_Ehdr</td> </tr> <tr> <td>GElf_Shdr</td> <td>Elf64_Shdr</td> </tr> <tr> <td>GElf_Section</td> <td>Elf64_Section</td> </tr> <tr> <td>GElf_Sym</td> <td>Elf64_Sym</td> </tr> <tr> <td>GElf_Syminfo</td> <td>Elf64_Syminfo</td> </tr> <tr> <td>GElf_Rel</td> <td>Elf64_Rel</td> </tr> <tr> <td>GElf_Rela</td> <td>Elf64_Rela</td> </tr> <tr> <td>GElf_Relr</td> <td>Elf64_Relr</td> </tr> <tr> <td>GElf_Phdr</td> <td>Elf64_Phdr</td> </tr> <tr> <td>GElf_Chdr</td> <td>Elf64_Chdr</td> </tr> <tr> <td>GElf_Dyn</td> <td>Elf64_Dyn</td> </tr> <tr> <td>GElf_Verdef</td> <td>Elf64_Verdef</td> </tr> <tr> <td>GElf_Verdaux</td> <td>Elf64_Verdaux</td> </tr> <tr> <td>GElf_Verneed</td> <td>Elf64_Verneed</td> </tr> <tr> <td>GElf_Vernaux</td> <td>Elf64_Vernaux</td> </tr> <tr> <td>GElf_Versym</td> <td>Elf64_Versym</td> </tr> <tr> <td>GElf_auxv_t</td> <td>Elf64_auxv_t</td> </tr> <tr> <td>GElf_Nhdr</td> <td>Elf64_Nhdr</td> </tr> <tr> <td>GElf_Move</td> <td>Elf64_Move</td> </tr> <tr> <td>GElf_Lib</td> <td>Elf64_Lib</td> </tr>
</table>
 <h2>GELF MACROS</h2>
<p>All <b>GELF_</b> macros are aliases for their <b>ELF64_</b> equivalents. See <b><a href="/docs/linux/man/5-elf/">elf</a>(5)</b> for more information regarding the underlying macros.</p>

<table> <tr style="border-bottom-style: solid;"> <td><b>GElf macro</b></td> <td><b>Underlying 64-bit macro</b></td> </tr> <tr> <td>GELF_ST_BIND</td> <td>ELF64_ST_BIND</td> </tr> <tr> <td>GELF_ST_TYPE</td> <td>ELF64_ST_TYPE</td> </tr> <tr> <td>GELF_ST_INFO</td> <td>ELF64_ST_INFO</td> </tr> <tr> <td>GELF_ST_VISIBILITY</td> <td>ELF64_ST_VISIBILITY</td> </tr> <tr> <td>GELF_M_INFO</td> <td>ELF64_M_INFO</td> </tr> <tr> <td>GELF_M_SIZE</td> <td>ELF64_M_SIZE</td> </tr> <tr> <td>GELF_M_SYM</td> <td>ELF64_M_SYM</td> </tr> <tr> <td>GELF_R_INFO</td> <td>ELF64_R_INFO</td> </tr> <tr> <td>GELF_R_TYPE</td> <td>ELF64_R_TYPE</td> </tr> <tr> <td>GELF_R_SYM</td> <td>ELF64_R_SYM</td> </tr>
</table>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
