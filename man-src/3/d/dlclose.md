---

title: "dlclose(3)"
name: "dlclose"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dlclose/"
description: "dlclose, dlopen, dlmopen – open and close a shared object"
---

<p>dlclose, dlopen, dlmopen – open and close a shared object</p> <h2>LIBRARY</h2>
<p>Dynamic linking library (<i>libdl</i>, <i>-ldl</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dlfcn.h&gt;
void *dlopen(const char *path, int flags);
int dlclose(void *handle);
#define _GNU_SOURCE
#include &lt;dlfcn.h&gt;
void *dlmopen(Lmid_t lmid, const char *path, int flags);</code></pre><h2>DESCRIPTION</h2> <h3>dlopen()</h3>
<p>The function <b>dlopen</b>() loads the dynamic shared object (shared library) file named by the null-terminated string <i>path</i> and returns an opaque &quot;handle&quot; for the loaded object. This handle is employed with other functions in the dlopen API, such as <b><a href="/docs/linux/man/3-dlsym/">dlsym</a></b>(3), <b><a href="/docs/linux/man/3-dladdr/">dladdr</a></b>(3), <b><a href="/docs/linux/man/3-dlinfo/">dlinfo</a></b>(3), and <b>dlclose</b>().</p>
<p>If <i>path</i> is NULL, then the returned handle is for the main program. If <i>path</i> contains a slash (&quot;/&quot;), then it is interpreted as a (relative or absolute) pathname. Otherwise, the dynamic linker searches for the object as follows (see <b>ld.so</b>(8) for further details):</p>
<dl> 
<dt>•</dt> 
<dd>(ELF only) If the calling object (i.e., the shared library or executable from which <b>dlopen</b>() is called) contains a DT_RPATH tag, and does not contain a DT_RUNPATH tag, then the directories listed in the DT_RPATH tag are searched.</dd> 
<dt>•</dt> 
<dd>If, at the time that the program was started, the environment variable <b>LD_LIBRARY_PATH</b> was defined to contain a colon-separated list of directories, then these are searched. (As a security measure, this variable is ignored for set-user-ID and set-group-ID programs.)</dd> 
<dt>•</dt> 
<dd>(ELF only) If the calling object contains a DT_RUNPATH tag, then the directories listed in that tag are searched.</dd> 
<dt>•</dt> 
<dd>The cache file <i>/etc/ld.so.cache</i> (maintained by <b><a href="/docs/linux/man/8-ldconfig/">ldconfig</a></b>(8)) is checked to see whether it contains an entry for <i>path</i>.</dd> 
<dt>•</dt> 
<dd>The directories <i>/lib</i> and <i>/usr/lib</i> are searched (in that order).</dd>
</dl>
<p>If the object specified by <i>path</i> has dependencies on other shared objects, then these are also automatically loaded by the dynamic linker using the same rules. (This process may occur recursively, if those objects in turn have dependencies, and so on.)</p>
<p>One of the following two values must be included in <i>flags</i>:</p>
<dl> 
<dt><b>RTLD_LAZY</b></dt> 
<dd>Perform lazy binding. Resolve symbols only as the code that references them is executed. If the symbol is never referenced, then it is never resolved. (Lazy binding is performed only for function references; references to variables are always immediately bound when the shared object is loaded.) Since glibc 2.1.1, this flag is overridden by the effect of the <b>LD_BIND_NOW</b> environment variable.</dd> 
<dt><b>RTLD_NOW</b></dt> 
<dd>If this value is specified, or the environment variable <b>LD_BIND_NOW</b> is set to a nonempty string, all undefined symbols in the shared object are resolved before <b>dlopen</b>() returns. If this cannot be done, an error is returned.</dd>
</dl>
<p>Zero or more of the following values may also be ORed in <i>flags</i>:</p>
<dl> 
<dt><b>RTLD_GLOBAL</b></dt> 
<dd>The symbols defined by this shared object will be made available for symbol resolution of subsequently loaded shared objects.</dd> 
<dt><b>RTLD_LOCAL</b></dt> 
<dd>This is the converse of <b>RTLD_GLOBAL</b>, and the default if neither flag is specified. Symbols defined in this shared object are not made available to resolve references in subsequently loaded shared objects.</dd> 
<dt><b>RTLD_NODELETE</b> (since glibc 2.2)</dt> 
<dd>Do not unload the shared object during <b>dlclose</b>(). Consequently, the object's static and global variables are not reinitialized if the object is reloaded with <b>dlopen</b>() at a later time.</dd> 
<dt><b>RTLD_NOLOAD</b> (since glibc 2.2)</dt> 
<dd>Don't load the shared object. This can be used to test if the object is already resident (<b>dlopen</b>() returns NULL if it is not, or the object's handle if it is resident). This flag can also be used to promote the flags on a shared object that is already loaded. For example, a shared object that was previously loaded with <b>RTLD_LOCAL</b> can be reopened with <b>RTLD_NOLOAD | RTLD_GLOBAL</b>.</dd> 
<dt><b>RTLD_DEEPBIND</b> (since glibc 2.3.4)</dt> 
<dd>Place the lookup scope of the symbols in this shared object ahead of the global scope. This means that a self-contained object will use its own symbols in preference to global symbols with the same name contained in objects that have already been loaded.</dd>
</dl>
<p>If <i>path</i> is NULL, then the returned handle is for the main program. When given to <b><a href="/docs/linux/man/3-dlsym/">dlsym</a></b>(3), this handle causes a search for a symbol in the main program, followed by all shared objects loaded at program startup, and then all shared objects loaded by <b>dlopen</b>() with the flag <b>RTLD_GLOBAL</b>.</p>
<p>Symbol references in the shared object are resolved using (in order): symbols in the link map of objects loaded for the main program and its dependencies; symbols in shared objects (and their dependencies) that were previously opened with <b>dlopen</b>() using the <b>RTLD_GLOBAL</b> flag; and definitions in the shared object itself (and any dependencies that were loaded for that object).</p>
<p>Any global symbols in the executable that were placed into its dynamic symbol table by <b><a href="/docs/linux/man/1-ld/">ld</a></b>(1) can also be used to resolve references in a dynamically loaded shared object. Symbols may be placed in the dynamic symbol table either because the executable was linked with the flag &quot;-rdynamic&quot; (or, synonymously, &quot;--export-dynamic&quot;), which causes all of the executable's global symbols to be placed in the dynamic symbol table, or because <b><a href="/docs/linux/man/1-ld/">ld</a></b>(1) noted a dependency on a symbol in another object during static linking.</p>
<p>If the same shared object is opened again with <b>dlopen</b>(), the same object handle is returned. The dynamic linker maintains reference counts for object handles, so a dynamically loaded shared object is not deallocated until <b>dlclose</b>() has been called on it as many times as <b>dlopen</b>() has succeeded on it. Constructors (see below) are called only when the object is actually loaded into memory (i.e., when the reference count increases to 1).</p>
<p>A subsequent <b>dlopen</b>() call that loads the same shared object with <b>RTLD_NOW</b> may force symbol resolution for a shared object earlier loaded with <b>RTLD_LAZY</b>. Similarly, an object that was previously opened with <b>RTLD_LOCAL</b> can be promoted to <b>RTLD_GLOBAL</b> in a subsequent <b>dlopen</b>().</p>
<p>If <b>dlopen</b>() fails for any reason, it returns NULL.</p> <h3>dlmopen()</h3>
<p>This function performs the same task as <b>dlopen</b>()—the <i>path</i> and <i>flags</i> arguments, as well as the return value, are the same, except for the differences noted below.</p>
<p>The <b>dlmopen</b>() function differs from <b>dlopen</b>() primarily in that it accepts an additional argument, <i>lmid</i>, that specifies the link-map list (also referred to as a <i>namespace</i>) in which the shared object should be loaded. (By comparison, <b>dlopen</b>() adds the dynamically loaded shared object to the same namespace as the shared object from which the <b>dlopen</b>() call is made.) The <i>Lmid_t</i> type is an opaque handle that refers to a namespace.</p>
<p>The <i>lmid</i> argument is either the ID of an existing namespace (which can be obtained using the <b><a href="/docs/linux/man/3-dlinfo/">dlinfo</a></b>(3) <b>RTLD_DI_LMID</b> request) or one of the following special values:</p>
<dl> 
<dt><b>LM_ID_BASE</b></dt> 
<dd>Load the shared object in the initial namespace (i.e., the application's namespace).</dd> 
<dt><b>LM_ID_NEWLM</b></dt> 
<dd>Create a new namespace and load the shared object in that namespace. The object must have been correctly linked to reference all of the other shared objects that it requires, since the new namespace is initially empty.</dd>
</dl>
<p>If <i>path</i> is NULL, then the only permitted value for <i>lmid</i> is <b>LM_ID_BASE</b>.</p> <h3>dlclose()</h3>
<p>The function <b>dlclose</b>() decrements the reference count on the dynamically loaded shared object referred to by <i>handle</i>.</p>
<p>If the object's reference count drops to zero and no symbols in this object are required by other objects, then the object is unloaded after first calling any destructors defined for the object. (Symbols in this object might be required in another object because this object was opened with the <b>RTLD_GLOBAL</b> flag and one of its symbols satisfied a relocation in another object.)</p>
<p>All shared objects that were automatically loaded when <b>dlopen</b>() was invoked on the object referred to by <i>handle</i> are recursively closed in the same manner.</p>
<p>A successful return from <b>dlclose</b>() does not guarantee that the symbols associated with <i>handle</i> are removed from the caller's address space. In addition to references resulting from explicit <b>dlopen</b>() calls, a shared object may have been implicitly loaded (and reference counted) because of dependencies in other shared objects. Only when all references have been released can the shared object be removed from the address space.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>dlopen</b>() and <b>dlmopen</b>() return a non-NULL handle for the loaded object. On error (file could not be found, was not readable, had the wrong format, or caused errors during loading), these functions return NULL.</p>
<p>On success, <b>dlclose</b>() returns 0; on error, it returns a nonzero value.</p>
<p>Errors from these functions can be diagnosed using <b><a href="/docs/linux/man/3-dlerror/">dlerror</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>dlopen (), dlmopen (), dlclose ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>dlopen</b>()</dt> 
 
<dt><b>dlclose</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>dlmopen</b>()</dt> 
 
<dt><b>RTLD_NOLOAD</b></dt> 
 
<dt><b>RTLD_NODELETE</b></dt> 
<dd>GNU.</dd> 
<dt><b>RTLD_DEEPBIND</b></dt> 
<dd>Solaris.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>dlopen</b>()</dt> 
 
<dt><b>dlclose</b>()</dt> 
<dd>glibc 2.0. POSIX.1-2001.</dd> 
<dt><b>dlmopen</b>()</dt> 
<dd>glibc 2.3.4.</dd>
</dl> <h2>NOTES</h2> <h3>dlmopen() and namespaces</h3>
<p>A link-map list defines an isolated namespace for the resolution of symbols by the dynamic linker. Within a namespace, dependent shared objects are implicitly loaded according to the usual rules, and symbol references are likewise resolved according to the usual rules, but such resolution is confined to the definitions provided by the objects that have been (explicitly and implicitly) loaded into the namespace.</p>
<p>The <b>dlmopen</b>() function permits object-load isolation—the ability to load a shared object in a new namespace without exposing the rest of the application to the symbols made available by the new object. Note that the use of the <b>RTLD_LOCAL</b> flag is not sufficient for this purpose, since it prevents a shared object's symbols from being available to <i>any</i> other shared object. In some cases, we may want to make the symbols provided by a dynamically loaded shared object available to (a subset of) other shared objects without exposing those symbols to the entire application. This can be achieved by using a separate namespace and the <b>RTLD_GLOBAL</b> flag.</p>
<p>The <b>dlmopen</b>() function also can be used to provide better isolation than the <b>RTLD_LOCAL</b> flag. In particular, shared objects loaded with <b>RTLD_LOCAL</b> may be promoted to <b>RTLD_GLOBAL</b> if they are dependencies of another shared object loaded with <b>RTLD_GLOBAL</b>. Thus, <b>RTLD_LOCAL</b> is insufficient to isolate a loaded shared object except in the (uncommon) case where one has explicit control over all shared object dependencies.</p>
<p>Possible uses of <b>dlmopen</b>() are plugins where the author of the plugin-loading framework can't trust the plugin authors and does not wish any undefined symbols from the plugin framework to be resolved to plugin symbols. Another use is to load the same object more than once. Without the use of <b>dlmopen</b>(), this would require the creation of distinct copies of the shared object file. Using <b>dlmopen</b>(), this can be achieved by loading the same shared object file into different namespaces.</p>
<p>The glibc implementation supports a maximum of 16 namespaces.</p> <h3>Initialization and finalization functions</h3>
<p>Shared objects may export functions using the <b>__attribute__((constructor))</b> and <b>__attribute__((destructor))</b> function attributes. Constructor functions are executed before <b>dlopen</b>() returns, and destructor functions are executed before <b>dlclose</b>() returns. A shared object may export multiple constructors and destructors, and priorities can be associated with each function to determine the order in which they are executed. See the <b>gcc</b> info pages (under &quot;Function attributes&quot;) for further information.</p>
<p>An older method of (partially) achieving the same result is via the use of two special symbols recognized by the linker: <b>_init</b> and <b>_fini</b>. If a dynamically loaded shared object exports a routine named <b>_init</b>(), then that code is executed after loading a shared object, before <b>dlopen</b>() returns. If the shared object exports a routine named <b>_fini</b>(), then that routine is called just before the object is unloaded. In this case, one must avoid linking against the system startup files, which contain default versions of these files; this can be done by using the <b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1) <i>-nostartfiles</i> command-line option.</p>
<p>Use of <b>_init</b> and <b>_fini</b> is now deprecated in favor of the aforementioned constructors and destructors, which among other advantages, permit multiple initialization and finalization functions to be defined.</p>
<p>Since glibc 2.2.3, <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3) can be used to register an exit handler that is automatically called when a shared object is unloaded.</p> <h3>History</h3>
<p>These functions are part of the dlopen API, derived from SunOS.</p> <h2>BUGS</h2>
<p>As at glibc 2.24, specifying the <b>RTLD_GLOBAL</b> flag when calling <b>dlmopen</b>() generates an error. Furthermore, specifying <b>RTLD_GLOBAL</b> when calling <b>dlopen</b>() results in a program crash (<b>SIGSEGV</b>) if the call is made from any object loaded in a namespace other than the initial namespace.</p> <h2>EXAMPLES</h2>
<p>The program below loads the (glibc) math library, looks up the address of the <b><a href="/docs/linux/man/3-cos/">cos</a></b>(3) function, and prints the cosine of 2.0. The following is an example of building and running the program:</p>

<pre>$<b> cc dlopen_demo.c -ldl</b>;
$<b> ./a.out</b>;
-0.416147
</pre><h3>Program source</h3>

<pre>#include &lt;dlfcn.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;gnu/lib-names.h&gt;  /* Defines LIBM_SO (which will be a
                               string such as &quot;libm.so.6&quot;) */
int
main(void)
{
    void *handle;
    typeof(double (double)) *cosine;
    char *error;
    handle = dlopen(LIBM_SO, RTLD_LAZY);
    if (!handle) {
        fprintf(stderr, &quot;%s\n&quot;, dlerror());
        exit(EXIT_FAILURE);
    }
    dlerror();    /* Clear any existing error */
    cosine = dlsym(handle, &quot;cos&quot;);
    /* The 2013 Technical Corrigendum 1 to POSIX.1-2008
       required that conforming implementations support
       converting 'void *' to a function pointer.  */
    error = dlerror();
    if (error != NULL) {
        fprintf(stderr, &quot;%s\n&quot;, error);
        exit(EXIT_FAILURE);
    }
    printf(&quot;%f\n&quot;, (*cosine)(2.0));
    dlclose(handle);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ld/">ld</a></b>(1), <b><a href="/docs/linux/man/1-ldd/">ldd</a></b>(1), <b><a href="/docs/linux/man/1-pldd/">pldd</a></b>(1), <b><a href="/docs/linux/man/3-dl_iterate_phdr/">dl_iterate_phdr</a></b>(3), <b><a href="/docs/linux/man/3-dladdr/">dladdr</a></b>(3), <b><a href="/docs/linux/man/3-dlerror/">dlerror</a></b>(3), <b><a href="/docs/linux/man/3-dlinfo/">dlinfo</a></b>(3), <b><a href="/docs/linux/man/3-dlsym/">dlsym</a></b>(3), <b><a href="/docs/linux/man/7-rtld-audit/">rtld-audit</a></b>(7), <b>ld.so</b>(8), <b><a href="/docs/linux/man/8-ldconfig/">ldconfig</a></b>(8)</p>
<p>gcc info pages, ld info pages</p>
