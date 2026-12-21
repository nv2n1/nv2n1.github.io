---

title: "dlinfo(3)"
name: "dlinfo"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dlinfo/"
description: "dlinfo – obtain information about a dynamically loaded object"
---

<p>dlinfo – obtain information about a dynamically loaded object</p> <h2>LIBRARY</h2>
<p>Dynamic linking library (<i>libdl</i>, <i>-ldl</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE
#include &lt;link.h&gt;
#include &lt;dlfcn.h&gt;
int dlinfo(void *restrict handle, int request, void *restrict info);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dlinfo</b>() function obtains information about the dynamically loaded object referred to by <i>handle</i> (typically obtained by an earlier call to <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3) or <b><a href="/docs/linux/man/3-dlmopen/">dlmopen</a></b>(3)). The <i>request</i> argument specifies which information is to be returned. The <i>info</i> argument is a pointer to a buffer used to store information returned by the call; the type of this argument depends on <i>request</i>.</p>
<p>The following values are supported for <i>request</i> (with the corresponding type for <i>info</i> shown in parentheses):</p>
<dl> 
<dt><b>RTLD_DI_LMID</b> (<i>Lmid_t *</i>)</dt> 
<dd>Obtain the ID of the link-map list (namespace) in which <i>handle</i> is loaded.</dd> 
<dt><b>RTLD_DI_LINKMAP</b> (<i>struct link_map **</i>)</dt> 
<dd>Obtain a pointer to the <i>link_map</i> structure corresponding to <i>handle</i>. The <i>info</i> argument points to a pointer to a <i>link_map</i> structure, defined in <i>&lt;link.h&gt;</i> as:</dd>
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
<dt><b>RTLD_DI_ORIGIN</b> (<i>char *</i>)</dt> 
<dd>Copy the pathname of the origin of the shared object corresponding to <i>handle</i> to the location pointed to by <i>info</i>.</dd> 
<dt><b>RTLD_DI_SERINFO</b> (<i>Dl_serinfo *</i>)</dt> 
<dd>Obtain the library search paths for the shared object referred to by <i>handle</i>. The <i>info</i> argument is a pointer to a <i>Dl_serinfo</i> that contains the search paths. Because the number of search paths may vary, the size of the structure pointed to by <i>info</i> can vary. The <b>RTLD_DI_SERINFOSIZE</b> request described below allows applications to size the buffer suitably. The caller must perform the following steps:</dd>
</dl> <dl> 
<dt>(1)</dt> 
<dd>Use a <b>RTLD_DI_SERINFOSIZE</b> request to populate a <i>Dl_serinfo</i> structure with the size (<i>dls_size</i>) of the structure needed for the subsequent <b>RTLD_DI_SERINFO</b> request.</dd> 
<dt>(2)</dt> 
<dd>Allocate a <i>Dl_serinfo</i> buffer of the correct size (<i>dls_size</i>).</dd> 
<dt>(3)</dt> 
<dd>Use a further <b>RTLD_DI_SERINFOSIZE</b> request to populate the <i>dls_size</i> and <i>dls_cnt</i> fields of the buffer allocated in the previous step.</dd> 
<dt>(4)</dt> 
<dd>Use a <b>RTLD_DI_SERINFO</b> to obtain the library search paths.</dd>
<dd>The <i>Dl_serinfo</i> structure is defined as follows:</dd> 
 
<dd><pre>typedef struct {
    size_t dls_size;           /* Size in bytes of
                                  the whole buffer */
    unsigned int dls_cnt;      /* Number of elements
                                  in 'dls_serpath' */
    Dl_serpath dls_serpath[1]; /* Actually longer,
                                  'dls_cnt' elements */
} Dl_serinfo;
    </pre> </dd> 
 
<dd>Each of the <i>dls_serpath</i> elements in the above structure is a structure of the following form:</dd> 
 
<dd><pre>typedef struct {
    char *dls_name;            /* Name of library search
                                  path directory */
    unsigned int dls_flags;    /* Indicates where this
                                  directory came from */
} Dl_serpath;
    </pre> </dd> 
 
<dd>The <i>dls_flags</i> field is currently unused, and always contains zero.</dd></dl>
<dl> 
<dt><b>RTLD_DI_SERINFOSIZE</b> (<i>Dl_serinfo *</i>)</dt> 
<dd>Populate the <i>dls_size</i> and <i>dls_cnt</i> fields of the <i>Dl_serinfo</i> structure pointed to by <i>info</i> with values suitable for allocating a buffer for use in a subsequent <b>RTLD_DI_SERINFO</b> request.</dd> 
<dt><b>RTLD_DI_TLS_MODID</b> (<i>size_t *</i>, since glibc 2.4)</dt> 
<dd>Obtain the module ID of this shared object's TLS (thread-local storage) segment, as used in TLS relocations. If this object does not define a TLS segment, zero is placed in <i>*info</i>.</dd> 
<dt><b>RTLD_DI_TLS_DATA</b> (<i>void **</i>, since glibc 2.4)</dt> 
<dd>Obtain a pointer to the calling thread's TLS block corresponding to this shared object's TLS segment. If this object does not define a PT_TLS segment, or if the calling thread has not allocated a block for it, NULL is placed in <i>*info</i>.</dd> 
<dt><b>RTLD_DI_PHDR</b> (<i>const ElfW(Phdr *)</i>, since glibc 2.34.1)</dt> 
<dd>Obtain the address of this shared object's program header and place it in <i>*info</i>. This <b>dlinfo</b> call returns the number of program headers in the shared object.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>dlinfo</b>() returns 0 (if not specified explicitly), or a positive value corresponding to the request. On error, it returns -1; the error can be diagnosed using <b><a href="/docs/linux/man/3-dlerror/">dlerror</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>dlinfo ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The sets of requests supported by the various implementations overlaps only partially.</p> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.3.3. Solaris.</p> <h2>EXAMPLES</h2>
<p>The program below opens a shared objects using <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3) and then uses the <b>RTLD_DI_SERINFOSIZE</b> and <b>RTLD_DI_SERINFO</b> requests to obtain the library search path list for the library. Here is an example of what we might see when running the program:</p>

<pre>$<b> ./a.out /lib64/libm.so.6</b>;
dls_serpath[0].dls_name = /lib64
dls_serpath[1].dls_name = /usr/lib64
</pre><h3>Program source</h3>

<pre>#define _GNU_SOURCE
#include &lt;dlfcn.h&gt;
#include &lt;link.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
    void *handle;
    Dl_serinfo serinfo;
    Dl_serinfo *sip;
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s &lt;libpath&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    /* Obtain a handle for shared object specified on command line.  */
    handle = dlopen(argv[1], RTLD_NOW);
    if (handle == NULL) {
        fprintf(stderr, &quot;dlopen() failed: %s\n&quot;, dlerror());
        exit(EXIT_FAILURE);
    }
    /* Discover the size of the buffer that we must pass to
       RTLD_DI_SERINFO.  */
    if (dlinfo(handle, RTLD_DI_SERINFOSIZE, &amp;serinfo) == -1) {
        fprintf(stderr, &quot;RTLD_DI_SERINFOSIZE failed: %s\n&quot;, dlerror());
        exit(EXIT_FAILURE);
    }
    /* Allocate the buffer for use with RTLD_DI_SERINFO.  */
    sip = malloc(serinfo.dls_size);
    if (sip == NULL) {
        perror(&quot;malloc&quot;);
        exit(EXIT_FAILURE);
    }
    /* Initialize the 'dls_size' and 'dls_cnt' fields in the newly
       allocated buffer.  */
    if (dlinfo(handle, RTLD_DI_SERINFOSIZE, sip) == -1) {
        fprintf(stderr, &quot;RTLD_DI_SERINFOSIZE failed: %s\n&quot;, dlerror());
        exit(EXIT_FAILURE);
    }
    /* Fetch and print library search list.  */
    if (dlinfo(handle, RTLD_DI_SERINFO, sip) == -1) {
        fprintf(stderr, &quot;RTLD_DI_SERINFO failed: %s\n&quot;, dlerror());
        exit(EXIT_FAILURE);
    }
    for (size_t j = 0; j &lt; serinfo.dls_cnt; j++)
        printf(&quot;dls_serpath[%zu].dls_name = %s\n&quot;,
               j, sip-&gt;dls_serpath[j].dls_name);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dl_iterate_phdr/">dl_iterate_phdr</a></b>(3), <b><a href="/docs/linux/man/3-dladdr/">dladdr</a></b>(3), <b><a href="/docs/linux/man/3-dlerror/">dlerror</a></b>(3), <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3), <b><a href="/docs/linux/man/3-dlsym/">dlsym</a></b>(3), <b>ld.so</b>(8)</p>
