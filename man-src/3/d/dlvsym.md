---

title: "dlvsym(3)"
name: "dlvsym"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dlvsym/"
description: "dlsym, dlvsym – obtain address of a symbol in a shared object or executable"
---

<p>dlsym, dlvsym – obtain address of a symbol in a shared object or executable</p> <h2>LIBRARY</h2>
<p>Dynamic linking library (<i>libdl</i>, <i>-ldl</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dlfcn.h&gt;
void *dlsym(void *restrict handle, const char *restrict symbol);
#define _GNU_SOURCE
#include &lt;dlfcn.h&gt;
void *dlvsym(void *restrict handle, const char *restrict symbol,
             const char *restrict version);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>dlsym</b>() takes a &quot;handle&quot; of a dynamic loaded shared object returned by <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3) along with a null-terminated symbol name, and returns the address where that symbol is loaded into memory. If the symbol is not found, in the specified object or any of the shared objects that were automatically loaded by <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3) when that object was loaded, <b>dlsym</b>() returns NULL. (The search performed by <b>dlsym</b>() is breadth first through the dependency tree of these shared objects.)</p>
<p>In unusual cases (see NOTES) the value of the symbol could actually be NULL. Therefore, a NULL return from <b>dlsym</b>() need not indicate an error. The correct way to distinguish an error from a symbol whose value is NULL is to call <b><a href="/docs/linux/man/3-dlerror/">dlerror</a></b>(3) to clear any old error conditions, then call <b>dlsym</b>(), and then call <b><a href="/docs/linux/man/3-dlerror/">dlerror</a></b>(3) again, saving its return value into a variable, and check whether this saved value is not NULL.</p>
<p>There are two special pseudo-handles that may be specified in <i>handle</i>:</p>
<dl> 
<dt><b>RTLD_DEFAULT</b></dt> 
<dd>Find the first occurrence of the desired symbol using the default shared object search order. The search will include global symbols in the executable and its dependencies, as well as symbols in shared objects that were dynamically loaded with the <b>RTLD_GLOBAL</b> flag.</dd> 
<dt><b>RTLD_NEXT</b></dt> 
<dd>Find the next occurrence of the desired symbol in the search order after the current object. This allows one to provide a wrapper around a function in another shared object, so that, for example, the definition of a function in a preloaded shared object (see <b>LD_PRELOAD</b> in <b>ld.so</b>(8)) can find and invoke the &quot;real&quot; function provided in another shared object (or for that matter, the &quot;next&quot; definition of the function in cases where there are multiple layers of preloading).</dd>
</dl>
<p>The <b>_GNU_SOURCE</b> feature test macro must be defined in order to obtain the definitions of <b>RTLD_DEFAULT</b> and <b>RTLD_NEXT</b> from <i>&lt;dlfcn.h&gt;</i>.</p>
<p>The function <b>dlvsym</b>() does the same as <b>dlsym</b>() but takes a version string as an additional argument.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the address associated with <i>symbol</i>. On failure, they return NULL; the error can be diagnosed using <b><a href="/docs/linux/man/3-dlerror/">dlerror</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>dlsym (), dlvsym ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>dlsym</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>dlvsym</b>()</dt> 
<dd>GNU.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>dlsym</b>()</dt> 
<dd>glibc 2.0. POSIX.1-2001.</dd> 
<dt><b>dlvsym</b>()</dt> 
<dd>glibc 2.1.</dd>
</dl> <h2>NOTES</h2>
<p>There are several scenarios when the address of a global symbol is NULL. For example, a symbol can be placed at zero address by the linker, via a linker script or with <i>--defsym</i> command-line option. Undefined weak symbols also have NULL value. Finally, the symbol value may be the result of a GNU indirect function (IFUNC) resolver function that returns NULL as the resolved value. In the latter case, <b>dlsym</b>() also returns NULL without error. However, in the former two cases, the behavior of GNU dynamic linker is inconsistent: relocation processing succeeds and the symbol can be observed to have NULL value, but <b>dlsym</b>() fails and <b>dlerror</b>() indicates a lookup error.</p> <h3>History</h3>
<p>The <b>dlsym</b>() function is part of the dlopen API, derived from SunOS. That system does not have <b>dlvsym</b>().</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dl_iterate_phdr/">dl_iterate_phdr</a></b>(3), <b><a href="/docs/linux/man/3-dladdr/">dladdr</a></b>(3), <b><a href="/docs/linux/man/3-dlerror/">dlerror</a></b>(3), <b><a href="/docs/linux/man/3-dlinfo/">dlinfo</a></b>(3), <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3), <b>ld.so</b>(8)</p>
