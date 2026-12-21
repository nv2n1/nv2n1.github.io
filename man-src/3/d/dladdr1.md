---

title: "dladdr1(3)"
name: "dladdr1"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dladdr1/"
description: "dladdr, dladdr1 – translate address to symbolic information"
---

<p>dladdr, dladdr1 – translate address to symbolic information</p> <h2>LIBRARY</h2>
<p>Dynamic linking library (<i>libdl</i>, <i>-ldl</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE
#include &lt;dlfcn.h&gt;
int dladdr(const void *addr, Dl_info *info);
int dladdr1(const void *addr, Dl_info *info, void **extra_info,
            int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>dladdr</b>() determines whether the address specified in <i>addr</i> is located in one of the shared objects loaded by the calling application. If it is, then <b>dladdr</b>() returns information about the shared object and symbol that overlaps <i>addr</i>. This information is returned in a <i>Dl_info</i> structure:</p>

<pre>typedef struct {
    const char *dli_fname;  /* Pathname of shared object that
                               contains address */
    void       *dli_fbase;  /* Base address at which shared
                               object is loaded */
    const char *dli_sname;  /* Name of symbol whose definition
                               overlaps <i>addr</i> */
    void       *dli_saddr;  /* Exact address of symbol named
                               in <i>dli_sname</i> */
} Dl_info;
</pre><p>If no symbol matching <i>addr</i> could be found, then <i>dli_sname</i> and <i>dli_saddr</i> are set to NULL.</p>
<p>The function <b>dladdr1</b>() is like <b>dladdr</b>(), but returns additional information via the argument <i>extra_info</i>. The information returned depends on the value specified in <i>flags</i>, which can have one of the following values:</p>
<dl> 
<dt><b>RTLD_DL_LINKMAP</b></dt> 
<dd>Obtain a pointer to the link map for the matched file. The <i>extra_info</i> argument points to a pointer to a <i>link_map</i> structure (i.e., <i>struct link_map **</i>), defined in <i>&lt;link.h&gt;</i> as:</dd>
<dd><pre>struct link_map {
    ElfW(Addr) l_addr;  /* Difference between the
                           address in the ELF file and
                           the address in memory */
    char      *l_name;  /* Absolute pathname where
                           object was found */
    ElfW(Dyn) *l_ld;    /* Dynamic section of the
                           shared object */
    struct link_map *l_next, *l_prev;
                        /* Chain of loaded objects */
    /* Plus additional fields private to the
       implementation */
};
    </pre> </dd></dl>
<dl> 
<dt><b>RTLD_DL_SYMENT</b></dt> 
<dd>Obtain a pointer to the ELF symbol table entry of the matching symbol. The <i>extra_info</i> argument is a pointer to a symbol pointer: <i>const ElfW(Sym) **</i>. The <i>ElfW</i>() macro definition turns its argument into the name of an ELF data type suitable for the hardware architecture. For example, on a 64-bit platform, <i>ElfW(Sym)</i> yields the data type name <i>Elf64_Sym</i>, which is defined in <i>&lt;elf.h&gt;</i> as:</dd>
<dd><pre>typedef struct  {
    Elf64_Word    st_name;     /* Symbol name */
    unsigned char st_info;     /* Symbol type and binding */
    unsigned char st_other;    /* Symbol visibility */
    Elf64_Section st_shndx;    /* Section index */
    Elf64_Addr    st_value;    /* Symbol value */
    Elf64_Xword   st_size;     /* Symbol size */
} Elf64_Sym;
    </pre> </dd> 
 
<dd>The <i>st_name</i> field is an index into the string table.</dd> 
 
<dd>The <i>st_info</i> field encodes the symbol's type and binding. The type can be extracted using the macro <b>ELF64_ST_TYPE(st_info)</b> (or <b>ELF32_ST_TYPE()</b> on 32-bit platforms), which yields one of the following values: <br/> <table> <tr> <td><b>Value</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>STT_NOTYPE</b></td> <td>Symbol type is unspecified</td> </tr> <tr> <td><b>STT_OBJECT</b></td> <td>Symbol is a data object</td> </tr> <tr> <td><b>STT_FUNC</b></td> <td>Symbol is a code object</td> </tr> <tr> <td><b>STT_SECTION</b></td> <td>Symbol associated with a section</td> </tr> <tr> <td><b>STT_FILE</b></td> <td>Symbol's name is filename</td> </tr> <tr> <td><b>STT_COMMON</b></td> <td>Symbol is a common data object</td> </tr> <tr> <td><b>STT_TLS</b></td> <td>Symbol is thread-local data object</td> </tr> <tr> <td><b>STT_GNU_IFUNC</b></td> <td>Symbol is indirect code object</td> </tr> </table></dd> 
 
<dd>The symbol binding can be extracted from the <i>st_info</i> field using the macro <b>ELF64_ST_BIND(st_info)</b> (or <b>ELF32_ST_BIND()</b> on 32-bit platforms), which yields one of the following values: <br/> <table> <tr> <td><b>Value</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>STB_LOCAL</b></td> <td>Local symbol</td> </tr> <tr> <td><b>STB_GLOBAL</b></td> <td>Global symbol</td> </tr> <tr> <td><b>STB_WEAK</b></td> <td>Weak symbol</td> </tr> <tr> <td><b>STB_GNU_UNIQUE</b></td> <td>Unique symbol</td> </tr> </table></dd> 
 
<dd>The <i>st_other</i> field contains the symbol's visibility, which can be extracted using the macro <b>ELF64_ST_VISIBILITY(st_info)</b> (or <b>ELF32_ST_VISIBILITY()</b> on 32-bit platforms), which yields one of the following values: <br/> <table> <tr> <td><b>Value</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>STV_DEFAULT</b></td> <td>Default symbol visibility rules</td> </tr> <tr> <td><b>STV_INTERNAL</b></td> <td>Processor-specific hidden class</td> </tr> <tr> <td><b>STV_HIDDEN</b></td> <td>Symbol unavailable in other modules</td> </tr> <tr> <td><b>STV_PROTECTED</b></td> <td>Not preemptible, not exported</td> </tr> </table></dd></dl> <h2>RETURN VALUE</h2>
<p>On success, these functions return a nonzero value. If the address specified in <i>addr</i> could be matched to a shared object, but not to a symbol in the shared object, then the <i>info-&gt;dli_sname</i> and <i>info-&gt;dli_saddr</i> fields are set to NULL.</p>
<p>If the address specified in <i>addr</i> could not be matched to a shared object, then these functions return 0. In this case, an error message is <i>not</i> available via <b><a href="/docs/linux/man/3-dlerror/">dlerror</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>dladdr (), dladdr1 ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>dladdr</b>()</dt> 
<dd>glibc 2.0.</dd> 
<dt><b>dladdr1</b>()</dt> 
<dd>glibc 2.3.3.</dd>
</dl>
<p>Solaris.</p> <h2>BUGS</h2>
<p>Sometimes, the function pointers you pass to <b>dladdr</b>() may surprise you. On some architectures (notably i386 and x86-64), <i>dli_fname</i> and <i>dli_fbase</i> may end up pointing back at the object from which you called <b>dladdr</b>(), even if the function used as an argument should come from a dynamically linked library.</p>
<p>The problem is that the function pointer will still be resolved at compile time, but merely point to the <i>plt</i> (Procedure Linkage Table) section of the original object (which dispatches the call after asking the dynamic linker to resolve the symbol). To work around this, you can try to compile the code to be position-independent: then, the compiler cannot prepare the pointer at compile time any more and <b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1) will generate code that just loads the final symbol address from the <i>got</i> (Global Offset Table) at run time before passing it to <b>dladdr</b>().</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dl_iterate_phdr/">dl_iterate_phdr</a></b>(3), <b><a href="/docs/linux/man/3-dlinfo/">dlinfo</a></b>(3), <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3), <b><a href="/docs/linux/man/3-dlsym/">dlsym</a></b>(3), <b>ld.so</b>(8)</p>
